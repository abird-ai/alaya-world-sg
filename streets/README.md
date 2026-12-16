# Singapore · streets v1

Island-wide street data for the Solo walk, not a routing service or legal
access map. Independent of the three small court readers.

## Input and rights

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
The two derivative databases are **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**,
not MIT. Keep attribution visible, link the licence and offer both databases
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
- Orientation context: 64 coastline exteriors, 1,591 water, 2,468 green
  and 124,529 building exterior rings. Outer rings only; no courtyards,
  openings, interiors or certified ground heights. Mapped building height
  where numeric, else levels × 3.1 m if available; zero means unknown.
  No other source combined with the OSM database.

## Binary layout

Little endian. Four ASCII magic bytes, uint32 padded header length, UTF-8
JSON padded with spaces to a four-byte boundary, then packed rows without
padding. Both headers identify the same input, rights, origin and frame.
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
- `SGC1` context.bin: `features` × `<IIBBH`: first point, count, kind
  (0 land, 1 water, 2 green, 3 building), reserved zero, height dm.
  Then `points` × `<ii`: x, z. Rings close implicitly.
