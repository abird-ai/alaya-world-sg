# Singapore · first outdoor studies

These are independent authoring windows, not surveyed boundaries or
real-world walking directions. The Solo island places both in the same
[street frame](../streets/README.md#binary-layout). Neither layout defines
a route between them. Review the footprint again after measuring rendering,
physical support and replacement on target devices.

## The Promontory, Marina Bay

[Map source](promontory/osm.geojson) · `earth/sg/promontory` ·
**© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright),
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**

Start at the southeast junction with Olympic Walk. Pass the two benches
on the east side and turn towards the reservoir. The first **154.15 m**
ends at the north point facing the bay. The low lawn, angular water's edge
and three towers across the water give this walk a distinctive silhouette
without needing a bridge, interior or road crossing.

- Full study: **460.96 m**, eight edges forming a simple ring. Follow
  `way/251795074` from `node/1947593973` via `2579686126` (north point) to
  `1947593969`, then `way/528509256` back to the start. Shared node IDs,
  not snapped endpoints. Both are mapped pedestrian ways with paving stones;
  neither supplies width or elevation. The viewpoint `node/6278002685` is
  0.65 m from the north point; it is not itself a certified standing surface.
- Minimum mapped centreline separations: **2.99 m** from the water and
  **1.66 m** from the lawn (rounded). Checked against the assembled outer
  ring of Marina Reservoir `relation/9542146` and grass `way/116801285`.
  The retained shoreline is only one outer member, **not** a closed water
  polygon.
- The [preview layout](promontory/court.json) offsets the route by 1.5 m
  on each side. This is an authored width, not measured paving. Bin
  `node/13605391148` lies **0.83 m** from the return line. The local
  preview keeps it solid and clears the centreline with a 0.36 m body
  radius. This is not a real-world safety or accessibility assessment.
- The guided walk follows the paving. Free walking also uses the lawn and
  open bank, excluding railings, furniture, trunks and planting beds.
  The two backland points close the design surface, not an observed coast
  or reservoir boundary. Planting, railings, furniture dimensions, facades,
  far quay and surrounding city massing are illustrative.
- Keep the underground mall, adjacent roads, pier, extra paths and open water
  out of the walk. Three hotel footprints and the elevated SkyPark are
  **distant visual references only**. Their height tags are not surveyed;
  never extrude the deck from the ground or make it a walkable level.

**Alternative:** a simple 591.3 m circuit around Lotus Pond in Bishan–Ang Mo
Kio Park also connects. In the SVY21 window E 27780–28060, N 38654–38846,
ways `198458363`, `361797986`, `117043441`, `531555817`, `198465369` and
`198458367` form a loop on shared nodes. It meets the end of a raised bridge
(`way/585704600`) and includes a shared cycleway.
[NParks](https://www.nparks.gov.sg/visit/parks/park-detail/bishan-ang-mo-kio-park)
also reports temporary bridge closures. Do not assume the notices identify
a particular OSM way or that the loop is closed. Defer the park until the
junctions are checked. [Toa Payoh Town Park](https://www.nparks.gov.sg/visit/parks/park-detail/toa-payoh-town-park)
is under redevelopment, not a shortcut to the residential study.

## Toa Payoh Apex

[Map source](toa-payoh-apex/osm.geojson) · `earth/sg/toa-payoh-apex` ·
**© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright),
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**

The [layout](toa-payoh-apex/court.json) uses **261–264, Toa Payoh East**.
One family fits four distinct outlines (476–563 m²), not four copies of
one tower. Blocks 262 and 263 share a 4.50 m edge at
nodes `5254667628` and `5254667629`; the footprints do not overlap in area.
Keep the common edge coincident and omit both facing façades there.
Exclude carpark 261A, mapped access paths and interiors.
No building is a destination or an assertion of residential access.

All four OSM `building:levels=36` values agree with the unique residential
HDB matches on **both** block number and uppercased street. No fuzzy or
postal-code matches. No metre heights are supplied. Do not derive 3D
rights from address data.

**Original design, not a reconstruction:**

- [Monsoon](../library/monsoon/family.json) assumes a 4.2 m ground storey,
  35 × 2.9 m upper pitches and a 1.35 m parapet: **107.05 m** to the cap.
  Fit whole bays around a 3.2 m target. Alternate shaded windows, glazing
  and screens with six-storey bands and terracotta, teal and ochre accents.
  Sign locations, plinth and roof details are authored. Solid ground floors;
  no inferred void decks, podium access or residential entrances.
- The outdoor garden occupies [−48, 48] × [−78, 78] m minus the four
  footprints and 24 planting beds, with clearance for the visitor. The
  **181 m** paved walk from (22, 60) to (0, −53), its rest point, planting
  and distant neighbourhood silhouettes are invented. No connection to
  Marina Bay or evidence of real pedestrian access.
- The [city design](singapore/README.md) keeps that walk as its source.
  It starts 15 m farther along the first leg, clear of Lorong 6, and
  omits beds that overlap mapped paths or roads. The **166 m** city
  walk ends at the same rest point.

## Working frames

GeoJSON is WGS84 **[longitude, latitude]** in degrees. Project once to
[SVY21 / Singapore TM (EPSG:3414)](https://epsg.io/3414) in metres. Request
**E, N** explicitly (e.g. PROJ `always_xy=True`); the native CRS axes are
northing first. Use double precision before subtracting the origin.

| Frame | E₀, N₀ (m) | Local study bounds (x, z in m) |
| --- | --- | --- |
| `sg-promontory-v1` | 30320, 29330 | [−90, 90] × [−80, 80] |
| `sg-toa-payoh-apex-v1` | 30460, 35030 | [−50, 50] × [−80, 80] |

- East/up/south: `x = E − E₀`, `z = N₀ − N`. The rectangles bound the
  studies, **not** walkable floors. Clip physical coverage separately from
  skyline and shoreline context. Keep identical vertices identical at seams.
- Vertical reference: **local design ground y = 0 m**, independently per
  study. Neither Singapore Height Datum, tide level nor ellipsoidal height.
  No terrain, depth, ramp or absolute altitude is inferred. A changed origin,
  axes or vertical reference needs a distinct frame and position review.
- Check: `[103.854548, 1.2821504]` → `(30362.661, 29399.207)` →
  `(42.661, −69.207)` in the Promontory frame. PROJ 9.8.1, inverse of
  EPSG:8886 then Singapore TM. The operation reports 1 m accuracy; numerical
  precision of the check is **not** positional accuracy of mapped features.

## Sources and rights

Reviewed 2026-12-15 UTC.

**Map layers:** © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
The two GeoJSON files are derivative databases available under the
[Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/),
not the repository MIT licence. No tiles, photographs or third-party models.

- [OpenStreetMap France Singapore PBF](https://download.openstreetmap.fr/extracts/asia/singapore-latest.osm.pbf),
  replication `7406991` at `2026-12-09T00:30:03Z`, SHA-256
  `298961635e343276cb84bd34733964829a5d879bf14f7c6d4511b5438134e89a`.
  Publisher checksum and state agreed. The URL moves; use the checked-in
  selections for builds, not a request for latest.
- Retain the selected features, source IDs, versions, ordered node references
  and relevant tags only. The two pedestrian ways are trimmed at existing
  junctions. Polygon exteriors wind counterclockwise. No inferred geometry,
  HDB joins, contributor accounts or image links. Way versions alone do not
  pin moved nodes; keep coordinates and snapshot identity together. On
  refresh review splits, shared nodes, access, geometry and local corrections
  before replacing a layer. Keep art and overrides outside these files.
- Preserve notices and licence links in data and documentation. Public use
  requires [visible credit](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines#Computer_games_and_simulations),
  including for outputs. Offer the corresponding derivative database or
  complete qualifying alterations in machine-readable form, free online,
  with share-alike and unrestricted access per ODbL §§4.2–4.7. Recheck
  compiled data, attribution, offline presentation and distribution before
  release. These selections do not license building designs or branding.

**Comparison only:** Contains information from Housing & Development Board,
[HDB Property Information](https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view),
accessed 2026-12-15 from data.gov.sg under the
[Singapore Open Data Licence 1.0](https://data.gov.sg/open-data-licence).
Updated 2026-10-08, coverage through 2025-12, 13,392 records. Commercial
reuse and adaptation permitted with conspicuous attribution and current
licence link; limited sublicensing, no endorsement, personal data or
third-party/design rights. No CSV or combined database distributed here.

**Not used as geometry:**

- [Overture](https://docs.overturemaps.org/attribution/): buildings and
  transportation are ODbL themes with additional source notices. No gap
  here justifies merging a second release or duplicating OSM geometry.
- [OneMap](https://www.onemap.gov.sg/legal/termsofuse.html): revocable,
  non-transferable site terms. Do not infer a right to redistribute or adapt
  viewer/API data into an editable world. [URA Master Plan](https://www.ura.gov.sg/Corporate/Planning/Master-Plan)
  is future land-use guidance, not as-built pedestrian support. NParks
  notices are context, not permission to trace maps or assume path widths.
- [NUS Urban Analytics Lab](https://github.com/ualsg/hdb3d-data): 2019-08-25
  reconstruction with OSM, HDB and OneMap dependencies, estimated heights,
  zero terrain and known matching errors. Method reference only.
