# Singapore · streets v1

Island-wide street data for the Solo walk, not a routing service or legal
access map. Independent of the three small court readers.

## Input and rights

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
The street databases and derived bus candidates are **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**,
not MIT. Keep attribution visible, link the licence and offer the databases
in machine-readable form on the same terms. The compiler is original code.
No map tiles, imagery, traffic feed, addresses of residents or user tracks.

- [OSM France Singapore PBF](https://download.openstreetmap.fr/extracts/asia/singapore-latest.osm.pbf),
  replication 7406991, 2026-12-09T00:30:03Z. The URL moves. Use only the
  reviewed SHA-256 in [compile.py](compile.py); a refresh needs new review.
- Local reproduction with Python 3.13, pyosmium 4.3.1, Shapely 2.1.2,
  pyproj 3.7.2 and NumPy. Supply an existing verified PBF and a fresh
  ignored destination; do not check in the PBF or compiler output.

```sh
python -I streets/compile.py "$pbf" exports/streets
```

## Bus candidates

After compiling the streets, run [buses.py](buses.py) here with the same
PBF and fresh output. No application checkout, SDK or network required.

```sh
python -I streets/buses.py "$pbf" exports/streets exports/bus-candidates.json
```

- Use the [selected roads](../districts/singapore/city.json) and matching
  SGD1 platforms. Keep LTA relation order, one-way and reverse travel,
  platform entry/exit roles and left kerbs. Missing ways, ambiguous border
  cuts, barriers and unmatched stops break a run. No live timetable.
- SGBC1 is an **authoring input**, not a playable route database. Bind
  `digest` to the PBF, `roads` to SGR1 and `platforms` to the ordered
  SGD1 `[node,x,z]` rows (SHA-256 of compact JSON, centimetres). Kerb
  and access refinements do not change these rows.
- `paths`: `[fromNode,toNode,x0,z0,…]` in street centimetres.
  `runs`: `[relation,service,choices]`. For each consecutive platform pair,
  keep up to three zero-based path indices in preference order: outside
  lane first, then inboard alternatives with the same berths. An empty
  list is a break, never permission to bridge a gap.
- Replication 7406991: 801 relations, 14,314 distinct candidates. The
  consumer must still qualify swept lanes, fixtures and both door landings.
  Keep generated files out of Git.

## Coverage

Boundary 536780, 17 outer ways, three polygons. Keep runs of two or more
consecutive in-boundary nodes, never connect across omitted portions. Four
ways straddle the border; no synthetic continuation to the frontier. Include
mapped service/private ways for context, not as permission. Exclude areas,
indoor routes, construction, proposed ways, corridors and non-linear classes.
No proof of completeness on the ground.

- 253,337 road/path sections, 785,537 nodes, 888,707 segments. Sum of
  projected lengths 17,335.84 km **including** parallel carriageways,
  service roads, footways and cycleways; not official road mileage.
- 117,480 sections with lane counts, 1,057 numeric widths, 79,593 one-way,
  5,066 bridge and 2,320 tunnel. Shared node IDs, not visual crossings,
  define graph joins. No turn relations, time-dependent restrictions,
  measured signal phases, surveyed lane boundaries or traffic volumes.
- The selected detail has 62 kerbs and 340 explicit foot grants. These
  are emitted with the street rows, not in a second pass. A small OSM
  test covered split sections, conditional access and kerb paint with
  unchanged roads. Recheck full output against the [selected pack](../districts/singapore/city.json)
  with replication 7406991 before replacing any bytes.
- Detail: 49,130 sections with directional turn-lane strings, 2,876 with
  a left bus lane, 1,888 with destinations, 17,090 selected surface tags;
  5,381 named bus stops with five-digit codes (2,894 tagged shelters).
  Counts describe the source selection, not signs observed on site. The
  same input reproduced both original databases byte for byte.
- Orientation context: 64 coastline exteriors, 1,591 water, 2,468 green
  and 124,529 building exterior rings. Outer rings only; no courtyards,
  openings, interiors or certified ground heights. Mapped building height
  where numeric, else levels × 3.1 m if available; zero means unknown.
  No other source combined with the OSM database.
- SGC2: 36,590 rings with positive numeric height or level-derived height;
  35,561 with positive rounded levels. 2,954 roof shapes, 4,242 roof
  colours, 1,156 wall materials and 1,710 wall colours. Preserve OSM ways
  231917869 (ION Orchard), 45098520 (Lau Pa Sat) and 47298635 (Buddha
  Tooth Relic Temple) for site-specific interpretation.
- 283 additional upper rings: non-underground building parts without a
  building tag, numeric height ≥35 m and >3 m above the parent height
  field. Require complete containment in the smallest eligible building
  and a compatible base (min_height ≤ parent height, or ≤6 m when unknown).
  Not a complete solid model. Upper parts add no walkable floors.
- 5,257 in-boundary natural=tree nodes; 90 palm and 11 Samanea hints.
  Sparse inventory, not a census. Decorative planting, dimensions without
  tags, storefronts, roof forms and colour choices are authored separately.

## Binary layout

Little endian. Four ASCII magic bytes, uint32 padded header length, UTF-8
JSON padded with spaces to a four-byte boundary, then packed rows without
padding. All headers identify the same input, rights, origin and frame.
`sg-streets-v1`: SVY21 / Singapore TM (EPSG:3414), always XY, east/south
centimetres: `x=round(100*(E−28000))`, `z=round(100*(38000−N))`.
Centimetre quantization is not survey accuracy.

- `SGR1` roads.bin: `ways` × `<IIHHHBBbBBB`: OSM way ID, first ref,
  count, version, name index, kind index, flags, layer, lanes (total low
  nibble, forward high), numeric km/h, width dm. Indices use header arrays.
  Flag bits low first: forward only, reverse only, restricted access,
  foot restricted, motorcar restricted, bridge, tunnel, foot crossing.
  Then `refs` × uint32 node index; `nodes` × `<iiIBB`: x, z, OSM ID low
  32 bits, high 8 bits, signal/crossing/barrier bits. Numeric tags are
  bounded by the fields; zero indicates missing/unparsed where applicable.
- `SGC2` context.bin: `features` × `<IHBBHH`: first point, count, kind
  (0 land, 1 water, 2 green, 3 building), rounded levels, form index,
  height dm. Header `forms` deduplicate use, material, wall/roof colours,
  roof shape and selected way IDs. Header `towers`: parent feature index,
  osmium area ID (2 × way ID or 2 × relation ID + 1), levels, height and
  low in dm, exterior points [x,z]. Then `points` × `<ii`: x, z. Rings
  close implicitly. Finally `trees` × `<iiQBH`: x, z, OSM node ID, form
  hint (0 unspecified, 1 palm, 2 Samanea), height dm. Zero height or levels
  means unknown. Not interchangeable with SGC1.
- `SGD1` detail.bin: binds to the exact `roads.bin` digest. One uint16
  index into header `styles` per way, then one byte per node, both in SGR1
  order. Node values: unknown 0, unmarked/informal 8, zebra 16,
  dots/dashes/lines 32, crossing=no 64. OR 128 for `barrier=kerb`; keep
  the SGR1 barrier bit. Header `publicFoot` lists emitted SGR1 section
  indices with restricted access, zero layer, no bridge or tunnel and an
  explicit `foot=yes|designated|permissive|official|allowed` without
  `foot:conditional`. No implied cycle or vehicle grant.
  Remaining UTF-8 JSON: stop rows
  `[OSM node id, x, z, ref, name, shelter=yes]`, same centimetre frame.
  Styles retain directional lane strings in driver order, explicit
  lane_markings=no, selected surfaces, forward one-way destinations and
  first-order bus lane data (count; full-day pattern from tagged hours).
  No live schedule, sign coordinates or guaranteed shelter geometry.
