"""Select Singapore's mapped transport network from a qualified local PBF."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import struct

import osmium as osm
from pyproj import Transformer
import shapely as geom

SOURCE = '298961635e343276cb84bd34733964829a5d879bf14f7c6d4511b5438134e89a'
ORIGIN = (28000, 38000)
PROJECT = Transformer.from_crs(4326, 3414, always_xy=True)
KINDS = ('motorway motorway_link trunk trunk_link primary primary_link secondary '
         'secondary_link tertiary tertiary_link residential unclassified living_street '
         'road service busway track pedestrian cycleway footway path steps bridleway raceway').split()
NOTICE = dict(credit='© OpenStreetMap contributors', license='https://opendatacommons.org/licenses/odbl/1-0/',
              source='https://download.openstreetmap.fr/extracts/asia/singapore-latest.osm.pbf',
              sha256=SOURCE, timestamp='2026-12-09T00:30:03Z', boundary=536780,
              frame='sg-streets-v1', epsg=3414, origin=ORIGIN, axes='east,south', units='cm')


def project(lon, lat):
    e, n = PROJECT.transform(lon, lat)
    return round((e - ORIGIN[0]) * 100), round((ORIGIN[1] - n) * 100)


def boundary(pbf):
    for r in osm.FileProcessor(pbf, osm.osm.RELATION).with_filter(osm.filter.IdFilter([536780])):
        ids = [m.ref for m in r.members if m.role == 'outer']
    lines = [geom.LineString([(n.lon, n.lat) for n in w.nodes])
             for w in osm.FileProcessor(pbf).with_locations().with_filter(osm.filter.IdFilter(ids))
             .with_filter(osm.filter.EntityFilter(osm.osm.WAY))]
    rings, cuts, dangles, invalid = geom.polygonize_full(lines)
    if len(lines) != 17 or len(rings.geoms) != 3 or any(not g.is_empty for g in (cuts, dangles, invalid)):
        raise ValueError('Incomplete Singapore border')
    region = geom.union_all(rings.geoms)
    geom.prepare(region)
    return region


def save(dest, magic, info, *parts):
    header = json.dumps(dict(NOTICE, **info), separators=(',', ':'), ensure_ascii=False).encode()
    header += b' ' * (-len(header) % 4)
    with dest.open('xb') as f:
        f.write(struct.pack('<4sI', magic, len(header)))
        f.write(header)
        for part in parts:
            f.write(part)
    print(dest.name, dest.stat().st_size, sha256(dest.read_bytes()).hexdigest(), flush=True)


def number(text, factor=1, maximum=255):
    try:
        return max(0, min(maximum, round(float(text.removesuffix(' m')) * factor)))
    except (ValueError, OverflowError):
        return 0


def active(tag):
    return tag not in (None, 'no', '0', 'false')


def markings(t, forward, reverse):
    # Keep lane order as seen by the driver. An unqualified turn:lanes
    # on a two-way road doesn't tell us which approach to paint.
    result = {}
    for direction, one in [('forward', forward), ('backward', reverse)]:
        turns = t.get('turn:lanes:' + direction, t.get('turn:lanes') if one else None)
        if turns:
            result[direction] = turns
    if t.get('lane_markings') == 'no':
        result['unlined'] = True
    if t.get('surface') in ('paving_stones', 'sett', 'concrete', 'wood', 'gravel', 'unpaved', 'dirt', 'sand'):
        result['surface'] = t['surface']
    if forward and t.get('busway:left') == 'lane':
        result['bus'] = 2 if t.get('lanes:bus') == '2' else 1
        if '07:30-23:00' in t.get('lanes:bus:conditional', ''):
            result['full'] = True
    if forward and t.get('destination'):
        result['destination'] = t['destination']
        if t.get('destination:ref'):
            result['route'] = t['destination:ref']
    return tuple(result.items())


def roads(pbf, country, dest):
    ids, names, marks = {}, {'': 0}, {}
    nodes, ways, refs = bytearray(), bytearray(), bytearray()
    classes, omitted, lengths, counts = Counter(), Counter(), Counter(), Counter()
    styles, crossings, stops, paint = {}, {}, [], bytearray()
    public_foot = []
    for n in osm.FileProcessor(pbf, osm.osm.NODE).with_filter(osm.filter.KeyFilter('highway', 'barrier')):
        hw, barrier = n.tags.get('highway'), n.tags.get('barrier')
        flags = (hw == 'traffic_signals' or n.tags.get('crossing') == 'traffic_signals') | (
            (hw == 'crossing') << 1) | (active(barrier) << 2)
        if flags:
            marks[n.id] = flags
        if hw == 'bus_stop':
            ref, name = n.tags.get('ref', ''), n.tags.get('name')
            if name and len(ref) == 5 and ref.isdecimal() and geom.intersects_xy(country, n.lon, n.lat):
                stops.append([n.id, *project(n.lon, n.lat), ref, name, n.tags.get('shelter') == 'yes'])
        crossing, pattern = n.tags.get('crossing'), n.tags.get('crossing:markings')
        if crossing == 'no':
            crossings[n.id] = 64
        elif crossing in ('unmarked', 'informal') or pattern == 'no':
            crossings[n.id] = 8
        elif crossing == 'zebra' or pattern in ('zebra', 'zebra:piano'):
            crossings[n.id] = 16
        elif pattern in ('dots', 'dashes', 'lines'):
            crossings[n.id] = 32
        if barrier == 'kerb':
            crossings[n.id] = crossings.get(n.id, 0) | 128
    for w in osm.FileProcessor(pbf).with_locations().with_filter(osm.filter.EntityFilter(osm.osm.WAY)).with_filter(osm.filter.KeyFilter('highway')):
        t = dict(w.tags)
        kind = t['highway']
        # The national extract also includes partial foreign relation members.
        # Treat every missing node as a break, never a shortcut.
        points = [(n.ref, n.lon, n.lat) if n.location.valid() else (0, 0, 0) for n in w.nodes]
        inside = geom.intersects_xy(country, [p[1] for p in points], [p[2] for p in points])
        if not inside.any():
            counts['outside'] += 1
            continue
        if any(not p[0] for p in points):
            raise ValueError(f'Incomplete Singapore way {w.id}')
        if kind not in KINDS or active(t.get('area')) or active(t.get('indoor')):
            omitted['area' if active(t.get('area')) else 'indoor' if active(t.get('indoor')) else kind] += 1
            continue
        if not inside.all():
            counts['border'] += 1
        oneway = t.get('oneway')
        forward = oneway in ('yes', '1', 'true') or (oneway is None and
                  (kind == 'motorway' or t.get('junction') in ('roundabout', 'circular')))
        reverse = oneway == '-1'
        closed = t.get('access', 'yes') not in ('yes', 'public', 'permissive', 'designated')
        foot = t.get('foot', 'yes') not in ('yes', 'designated', 'permissive', 'official', 'allowed')
        motor = t.get('motorcar', t.get('motor_vehicle', t.get('vehicle', 'yes'))) not in ('yes', 'designated', 'permissive')
        bridge = active(t.get('bridge'))
        tunnel = active(t.get('tunnel')) and t['tunnel'] not in ('building_passage', 'covered')
        layer = t.get('layer', '0')
        grade = int(layer) if layer.lstrip('-').isdigit() else 0
        flags = sum(int(flag) << i for i, flag in enumerate((forward, reverse, closed, foot, motor,
                     bridge, tunnel, t.get('footway') == 'crossing')))
        # The SGR1 foot bit alone cannot distinguish missing and explicit grants.
        grant = (closed and not (foot or grade or bridge or tunnel) and
                 'foot' in t and 'foot:conditional' not in t)
        name = t.get('name', t.get('ref', ''))
        lanes = number(t.get('lanes', ''), maximum=15) + 16 * number(t.get('lanes:forward', ''), maximum=15)
        width = number(t.get('width', ''), 10)
        speed = number(t.get('maxspeed', ''))
        start, last = len(refs) // 4, None
        for i, (ref, lon, lat) in enumerate(points):
            if inside[i]:
                if ref not in ids:
                    x, z = project(lon, lat)
                    ids[ref] = len(ids)
                    nodes.extend(struct.pack('<iiIBB', x, z, ref & 0xffffffff, ref >> 32, marks.get(ref, 0)))
                idx = ids[ref]
                refs.extend(struct.pack('<I', idx))
                xy = struct.unpack_from('<ii', nodes, 14 * idx)
                if last:
                    lengths[kind] += ((xy[0]-last[0])**2 + (xy[1]-last[1])**2)**.5 / 100
                last = xy
            if not inside[i] or i == len(points)-1:
                end = len(refs) // 4
                if end-start >= 2:
                    if grant:
                        public_foot.append(len(ways) // 20)
                    ways.extend(struct.pack('<IIHHHBBbBBB', w.id, start, end-start, w.version,
                                names.setdefault(name, len(names)), KINDS.index(kind), flags,
                                grade, lanes, speed, width))
                    style = markings(t, forward, reverse)
                    paint.extend(struct.pack('<H', styles.setdefault(style, len(styles))))
                    classes[kind] += 1
                    counts['bridge'] += bridge
                    counts['tunnel'] += tunnel
                    counts['lanes'] += bool(lanes % 16)
                    counts['oneway'] += forward or reverse
                    counts['width'] += bool(width)
                else:
                    del refs[start*4:]
                start, last = len(refs) // 4, None
    print('ways', classes, 'omitted', omitted, 'inventory', counts)
    print('metres', {k: round(v, 2) for k,v in lengths.items()}, 'total', sum(lengths.values()))
    print('nodes', len(ids), 'refs', len(refs)//4, 'ways', len(ways)//20, 'names', len(names))
    save(dest/'roads.bin', b'SGR1', dict(names=list(names), kinds=KINDS, nodes=len(ids), ways=len(ways)//20,
         refs=len(refs)//4, metres=round(sum(lengths.values()))), ways, refs, nodes)
    patterns = bytes(crossings.get(node, 0) for node in ids)
    info = dict(roads=sha256((dest/'roads.bin').read_bytes()).hexdigest(), ways=len(ways)//20,
                nodes=len(ids), styles=[dict(s) for s in styles], stops=len(stops), publicFoot=public_foot)
    print('styles', len(styles), 'crossings', Counter(patterns), 'bus stops', len(stops))
    save(dest/'detail.bin', b'SGD1', info, paint, patterns,
         json.dumps(stops, separators=(',', ':'), ensure_ascii=False).encode())


def building(tags, way):
    # Descriptive attributes only, not address, tenant or contact tags.
    result = {'use': tags['building']}
    for key, prop in [('building:material', 'material'), ('building:colour', 'colour'),
                      ('roof:shape', 'roof'), ('roof:colour', 'tile')]:
        if tags.get(key):
            result[prop] = tags[key]
    if way in (231917869, 45098520, 47298635):
        result['way'] = way
    return tuple(result.items())


def towers(footprints, parts):
    # Select upper volumes, never a second ground footprint. Prefer the
    # smallest enclosing building where mapping includes a larger podium.
    spatial = geom.STRtree([part[0] for part in parts])
    selected = {}
    for index, points, base in footprints:
        ring = geom.Polygon(points)
        candidates = spatial.query(ring)
        if not len(candidates) or not ring.is_valid:
            continue
        for i in candidates:
            poly, data = parts[i]
            if data['height'] <= base + 30 or data['low'] > (base or 60):
                continue
            if i in selected and selected[i][0] <= ring.area:
                continue
            if ring.covers(poly):
                selected[i] = (ring.area, dict(data, parent=index))
    return [selected[i][1] for i in sorted(selected)]


def plants(pbf, country):
    trees, counts = bytearray(), Counter()
    for n in osm.FileProcessor(pbf).with_filter(osm.filter.EntityFilter(osm.osm.NODE)).with_filter(
            osm.filter.TagFilter(('natural', 'tree'))):
        if not geom.intersects_xy(country, n.lon, n.lat):
            continue
        t = n.tags
        genus = (t.get('genus') or t.get('species') or '').lower().split(' ')[0]
        palm = t.get('leaf_type') == 'palm' or genus in ('areca', 'cocos', 'phoenix', 'roystonea')
        form = 1 if palm else 2 if genus == 'samanea' else 0
        height = number(t.get('height', ''), 10, 600)
        trees.extend(struct.pack('<iiQBH', *project(n.lon, n.lat), n.id, form, height))
        counts[form] += 1
    print('trees', counts)
    return trees


def context(pbf, country, dest):
    # Exterior massing for orientation only. No address/occupant data.
    index, vertices, counts = bytearray(), bytearray(), Counter()

    forms, footprints, parts = {(): 0}, [], []

    def add(kind, points, height=0, levels=0, form=()):
        if len(points) < 3:
            return
        if kind == 3:
            footprints.append((len(index)//12, points, height))
        index.extend(struct.pack('<IHBBHH', len(vertices)//8, len(points), kind, levels,
                                 forms.setdefault(form, len(forms)), height))
        for x, z in points:
            vertices.extend(struct.pack('<ii', x, z))
        counts[kind] += 1

    coast = []
    for w in osm.FileProcessor(pbf).with_locations().with_filter(osm.filter.EntityFilter(osm.osm.WAY)).with_filter(osm.filter.TagFilter(('natural', 'coastline'))):
        if all(n.location.valid() for n in w.nodes):
            coast.append(geom.LineString([(n.lon, n.lat) for n in w.nodes]))
    for island in geom.polygonize(coast).geoms:
        if country.contains(island.representative_point()):
            add(0, [project(*p) for p in list(island.exterior.coords)[:-1]])

    for area in osm.FileProcessor(pbf).with_locations().with_areas().with_filter(
            osm.filter.EntityFilter(osm.osm.AREA)).with_filter(
                osm.filter.KeyFilter('building', 'building:part', 'natural', 'landuse', 'leisure')):
        tags = area.tags
        if active(tags.get('building:part')) and 'building' not in tags:
            high = number(tags.get('height', ''), 10, 4000)
            low = number(tags.get('min_height', ''), 10, 4000)
            if high >= 350 and low < high and tags.get('location') != 'underground':
                for ring in area.outer_rings():
                    points = [project(n.lon, n.lat) for n in ring][:-1]
                    polygon = geom.Polygon(points)
                    if polygon.is_valid:
                        parts.append((polygon, dict(id=area.id, points=points, height=high, low=low,
                                                   levels=number(tags.get('building:levels', '')))))
        if tags.get('natural') == 'water' or tags.get('landuse') in ('reservoir', 'basin'):
            kind = 1
        elif tags.get('natural') == 'wood' or tags.get('landuse') == 'forest' or tags.get('leisure') in ('park', 'garden'):
            kind = 2
        elif tags.get('building') not in (None, 'no', 'roof', 'construction', 'bridge', 'carport') and tags.get('location') != 'underground':
            kind = 3
        else:
            continue
        height = number(tags.get('height', ''), 10, 4000) or number(tags.get('building:levels', ''), 31, 4000)
        for ring in area.outer_rings():
            if not geom.intersects_xy(country, ring[0].lon, ring[0].lat):
                continue
            points = [project(n.lon, n.lat) for n in ring][:-1]
            if kind == 3:
                add(kind, points, height, number(tags.get('building:levels', '')),
                    building(tags, area.orig_id() if area.from_way() else None))
            else:
                add(kind, points)
    raised = towers(footprints, parts)
    trees = plants(pbf, country)
    print('context', counts, 'forms', len(forms), 'towers', len(raised))
    info = dict(features=len(index)//12, points=len(vertices)//8, forms=[dict(s) for s in forms],
                towers=raised, trees=len(trees)//19)
    save(dest/'context.bin', b'SGC2', info, index, vertices, trees)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pbf', type=Path)
    parser.add_argument('dest', type=Path)
    args = parser.parse_args()
    if sha256(args.pbf.read_bytes()).hexdigest() != SOURCE:
        raise ValueError('Expected reviewed Singapore extract')
    args.dest.mkdir(parents=True, exist_ok=False)
    region = boundary(args.pbf)
    roads(args.pbf, region, args.dest)
    context(args.pbf, region, args.dest)
