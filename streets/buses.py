"""Prepare ordered LTA bus lane candidates from the selected Singapore streets."""
import argparse
from hashlib import file_digest, sha256
import json
from math import floor
from pathlib import Path
from struct import unpack_from
from typing import NamedTuple

import osmium

CREDIT = '© OpenStreetMap contributors · ODbL 1.0'
FORWARD, REVERSE, LIMITED, NO_CAR, BRIDGE, TUNNEL = 1, 2, 4, 16, 32, 64
PATHS = {'footway', 'pedestrian', 'cycleway', 'path', 'steps', 'bridleway'}


def members(pbf):
    for r in osmium.FileProcessor(pbf, osmium.osm.RELATION):
        if r.tags.get('route') != 'bus' or r.tags.get('network') != 'Land Transport Authority':
            continue
        stops = [(m.ref, m.role) for m in r.members if m.type == 'n' and m.role.startswith('platform')]
        yield r.id, r.tags['ref'], stops, [m.ref for m in r.members if m.type == 'w']


def header(data, magic):
    if data[:4] != magic:
        raise ValueError('Wrong street format')
    end = 8 + unpack_from('<I', data, 4)[0]
    return json.loads(data[8:end]), end


class Way(NamedTuple):
    direction: int
    side: float
    nodes: list[tuple[int, complex, int]]

    @property
    def ends(self):
        return self.nodes[0][0], self.nodes[-1][0]


def network(data, header, offset, wanted):
    # SGR1 references, not proximity, determine joins. Keep only route ways.
    refs = offset + 20 * header['ways']
    nodes = refs + 4 * header['refs']

    def node(ref):
        index, = unpack_from('<I', data, refs + 4 * ref)
        x, z, mark = unpack_from('<ii5xB', data, nodes + 14 * index)
        return index, complex(x / 100, z / 100), mark & 4

    ways = {}
    for i in range(header['ways']):
        key, first, count, kind, flags, grade, lanes, width = unpack_from('<IIH4xBBbBxB', data, offset + 20 * i)
        if key not in wanted or grade or flags & (LIMITED | NO_CAR | BRIDGE | TUNNEL):
            continue
        kind = header['kinds'][kind]
        if kind in PATHS:
            continue
        one = flags & (FORWARD | REVERSE)
        major = kind in ('motorway', 'trunk', 'primary', 'secondary')
        lanes = lanes & 15 or ((3 if one else 4) if major else (1 if one or kind == 'service' else 2))
        half = (width / 10 or {'track': 3.6, 'service': 4.5}.get(kind, lanes * 3.25 + .5)) / 2
        if half < 1.5:
            continue
        # Multiple clipped parts of the same way are not a continuation.
        if key in ways:
            ways[key] = None
            continue
        side = max(0, half - (2.25 if half > 4 else 1.8))
        ways[key] = Way(one, side, [node(j) for j in range(first, first + count)])
    return ways


# Points use x + z*i in metres, east/south. Multiplication by -i turns left.
class Edge(NamedTuple):
    a: complex
    b: complex
    unit: complex
    side: float
    part: int

    def offset(self, move):
        return -1j * self.unit * min(self.side, max(1.5, self.side - move))


def trace(ways, ids):
    part, previous = 0, None
    for i, key in enumerate(ids):
        way = ways.get(key)
        if not way:
            previous = None
            continue
        one, side, nodes = way
        start, end = way.ends
        reverse = one & REVERSE
        if not one:
            if previous in (start, end):
                reverse = previous == end
            elif i + 1 < len(ids) and (following := ways.get(ids[i + 1])):
                reverse = start in following.ends
        if reverse:
            nodes = nodes[::-1]
        if nodes[0][0] != previous:
            part += 1
        for (_, a, blocked), (_, b, barrier) in zip(nodes, nodes[1:]):
            if blocked or barrier:
                part += 1
            elif (length := abs(b - a)) > .1:
                yield Edge(a, b, (b - a) / length, side, part)
        previous = nodes[-1][0]


class Berth(NamedTuple):
    index: int
    point: complex
    part: int


def locate(edges, stop, cursor):
    # Prefer the first pass of a loop. The door is 3.8 m ahead of the centre.
    best, match = 11, None
    for i in range(cursor, len(edges)):
        if match and i > match.index + 5:
            break
        a, b, unit, side, part = edges[i]
        delta = (stop - a) * unit.conjugate()
        if delta.real < -1 or delta.real > abs(b - a) + 1 or -delta.imag < side + .8:
            continue
        p = a + unit * min(abs(b - a), max(0, delta.real)) - 1j * unit * side
        distance = abs(p - 1j * unit * 3.5 - stop)
        if distance < best:
            best, match = distance, Berth(i, p - unit * 3.8, part)
    return match


def lane(edges, start, end, inset):
    # Taper the inboard alternatives into the same two berths.
    path = [start.point]
    for i in range(start.index, end.index):
        edge, after = edges[i], edges[i + 1]
        b = edge.b
        move = min(inset, abs(b - start.point) / 7, abs(b - end.point) / 7)
        mid = (b + edge.offset(move) + (b + after.offset(move))) / 2
        if i == end.index - 1 and ((end.point - mid) * after.unit.conjugate()).real <= 0:
            continue
        if abs(path[-1] - mid) > 1 and abs(mid - end.point) > 2:
            path.append(mid)
    path.append(end.point)
    rounded = [start.point]
    for a, b, c in zip(path, path[1:], path[2:]):
        u, v = (b - a) / abs(b - a), (c - b) / abs(c - b)
        dot = (u * v.conjugate()).real
        if dot < -.35:
            return None
        if dot < .95:
            radius = min(5, .4 * abs(b - a), .4 * abs(c - b))
            p, q = b - u * radius, b + v * radius
            rounded.extend((p, (2 * b + p + q) / 4, q))
        else:
            rounded.append(b)
    rounded.append(end.point)
    # Centimetres, with ties towards positive infinity.
    return tuple(floor(t * 100 + .5) for p in rounded for t in (p.real, p.imag))


def candidates(routes, ways, stops):
    paths, runs = {}, []
    for relation, ref, platforms, ids in routes:
        edges = list(trace(ways, ids))
        previous, cursor, run = None, 0, []
        for i, (stop, role) in enumerate(platforms):
            berth = locate(edges, stops[stop], cursor) if stop in stops else None
            if i:
                choices = []
                origin, prior_role = platforms[i - 1]
                if (previous and berth and previous.part == berth.part and abs(berth.point - previous.point) > 35
                        and role != 'platform_entry_only' and prior_role != 'platform_exit_only'):
                    for inset in (0, 1.7, 3.1):
                        if xy := lane(edges, previous, berth, inset):
                            choices.append(paths.setdefault((origin, stop, *xy), len(paths)))
                run.append(choices)  # Empty means break, never skip to the next match.
            previous = berth
            if berth:
                cursor = berth.index
        runs.append((relation, ref, run))
    return list(paths), runs


def prepare(pbf, streets, output):
    city = json.loads((Path(__file__).parent.parent / 'districts/singapore/city.json').read_bytes())
    roads, detail = (streets / 'roads.bin').read_bytes(), (streets / 'detail.bin').read_bytes()
    digest = sha256(roads).hexdigest()
    if digest != city['packs']['roads']['sha256']:
        raise ValueError('Expected selected roads.bin')
    r, offset = header(roads, b'SGR1')
    d, paint = header(detail, b'SGD1')
    with pbf.open('rb') as f:
        source = file_digest(f, 'sha256').hexdigest()
    if (source != r['sha256'] or r['frame'] != city['grid']['frame'] or d['roads'] != digest or
            any(d[k] != r[k] for k in ('sha256', 'frame', 'ways', 'nodes'))):
        raise ValueError('Mismatched Singapore street source or detail')
    rows = json.loads(detail[paint + 2 * r['ways'] + r['nodes']:])
    stops = {key: complex(x / 100, z / 100) for key, x, z, *_ in rows}
    if len(stops) != d['stops']:
        raise ValueError('Invalid platform inventory')
    positions = json.dumps([row[:3] for row in rows], separators=(',', ':')).encode()
    routes = list(members(pbf))
    ways = network(roads, r, offset, {key for *_, ids in routes for key in ids})
    paths, runs = candidates(routes, ways, stops)
    with output.open('x', encoding='utf-8') as f:
        json.dump(dict(format='SGBC1', credit=CREDIT, frame=r['frame'], digest=source, roads=digest,
                       platforms=sha256(positions).hexdigest(), paths=paths, runs=runs),
                  f, ensure_ascii=False, separators=(',', ':'))
    print(len(routes), 'relations,', len(paths), 'candidate legs')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pbf', type=Path)
    parser.add_argument('streets', type=Path)
    parser.add_argument('output', type=Path)
    prepare(**vars(parser.parse_args()))
