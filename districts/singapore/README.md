# Singapore city selection

Start at [city.json](city.json) and [layout.json](layout.json).
Even inside a site folder, file references start here in `singapore/`.
Use [Changi](changi/) for terminals and Jewel, [Marina Bay](marina-bay/)
for waterfront architecture and [inland](inland/) for the shared survey,
[Fort Canning](inland/fort-canning.json), [gardens](inland/botanic.json)
and [lakeside](inland/lakeside.json). Shared drawings and models live
in [art](art/). Source folders do not define delivery boundaries.

[Leisure 1](leisure.json) (World dev.119) selects the park dogs, stage
and audience slots, benches and telescope sights. Keep stations aligned
with the quay. Omit performers to leave the waterfront without music.
This does not transfer rights to any recording.

**Activities 1 · unselected proposals.** For a local review with matching
tools, add this member inside `art` in a **copy** of `city.json`:

```json
{
  "activities": ["sentosa/palawan.json", "kallang/activities.json",
                 "marina-bay/gallery-walk.json", "neighbours/activities.json"]
}
```

[Palawan](sentosa/palawan.md), [Kallang](kallang/SOURCES.md),
[Marina Bay](marina-bay/gallery-walk.md) and the
[neighbourhood walks](neighbours/SOURCES.md) own their respective sources,
placements and rights. The ordered list resolves to three courts, eight
routines and twenty friends. Edit the owning file, not a combined export;
recheck the full list. These are fictional Solo activities, not Live events
or changes to public access. Keep the selected walk and contacts intact.

[Area 1](city.json): `areas` assigns whole groups to stable
`<city-key>/<lowercase-hyphenated-place>` names. Keep the shared root
and each area within 512 KiB of compact UTF-8 including metadata. Split
by neighborhood, never by array index. Review ownership changes as a new
selection; preserve routes, frame and the single owner of each crossing.

- [Podi & Poriyal](little-india/podi-poriyal.json) · `podi-poriyal`,
  486 Serangoon Road, Singapore 218151. Walk straight from
  `/at/1.313921,103.85717?heading=128&solo=1`. The long verandah and
  open bar face Sturdee Road North. Local `little-india` candidate:
  walk-v29, keyed Shopfront inventory and matching client.
  - [Building 871541907](https://www.openstreetmap.org/way/871541907),
    © OpenStreetMap contributors, [ODbL 1.0](../../streets/README.md).
    Exact pack corners in `sg-streets-v1` (metres east/south). Frontage
    ~6.58 m, left edge ~26.75 m. Pack height 0 means unknown. Use
    the separate estimated 8.85 m crown, not a corrected pack height.
  - [Restaurant](https://podiandporiyal.com/) for the brick corner,
    upper storey, evening lanterns and banana-leaf service.
    [Indoor Area](https://www.tagvenue.com/sg/rooms/singapore/97828/podi-poriyal/indoor-area)
    and [venue gallery](https://www.tagvenue.com/sg/venues/singapore/58347/podi-poriyal)
    for the turned timber arcade, blinds, banquette, brass display,
    tables and bar. No measured plan found. Inferred ground floor,
    doors, fittings, tile design and lighting; no upstairs event-room
    or kitchen access. Original model under the repository MIT licence;
    photographs are references only, not distributed.
- [Monk’s Brew Club](katong/monks-brew-club.json) · `monks-brew-club`,
  57 East Coast Road, Katong 428773. Approach on foot from
  `/at/1.30506,103.903412?heading=326&solo=1`. The double doors open
  on approach; follow the aisle between the espresso bar and tables.
  First selected in walk-v28 as a single Shopfront 1. The dev.108
  draft selects Shopfront 3 in `east-coast` and joins 57 and 59.
  Edit the repeated groups and [fixed fittings](katong/club-fittings.json)
  with the doorway, occupants, lights, signs and solids. Keep the two
  directed lots, shared wall and original pack heights intact.
  - [Building 310644605](https://www.openstreetmap.org/way/310644605),
    © OpenStreetMap contributors, [ODbL 1.0](../../streets/README.md).
    Use the exact four corners and 6.2 m pack height in `sg-streets-v1`
    (metres east/south). One mapped unit, about 4.85 × 24.25 m. Not a
    measured tenancy or a surveyed roof.
  - [Club](https://monksbrew.club/) and [gallery](https://monksbrew.club/gallery)
    for levels, finishes, furniture and lighting; [Eatbook](https://eatbook.sg/monks-brew-club/)
    for the screen, glazing and street seating. No measured plan located.
    Level 1 only: door swing, ceiling, fittings and rear extent are
    estimates. No access to the upstairs workspace. Original model and
    labels under the repository MIT licence; no photographs included.
  - The joined room includes adjoining [59](https://www.openstreetmap.org/way/310644621)
    for a roughly 10.62 × 24.25 m combined outline. [Front](https://laptopfriendly.co/images/places/singapore/monks-brew-club/monks-brew-club--singapore.jpg),
    [left lounge](https://ordinarypatrons.com/wp-content/uploads/2025/02/Monks-Brew-1.jpg),
    [right aisle](https://ordinarypatrons.com/wp-content/uploads/2024/07/Cafe-East-Coast-Road-Monks-Brew-Club-1.jpg)
    and [planted island](https://girleatworld.net/wp-content/uploads/2025/06/monks-brew-club-3.jpg)
    inform the joined room, not a surveyed tenancy.
- [East Coast Road](katong/parade.json) · Parade 1 in World dev.109.
  The same two lots locate the whole street, even with the café closed.
  `fronts` follows the party walls; the fourth entry only supplies the roof
  above the joined shop. `elevations` covers the mall, Red House and rear
  extension. Edit the permanent frontage with its contact; only close trim
  may disappear at distance. Check both pavements, the turn gaps, cycleway
  and approach to the footbridge before proposing a selection.
  - [Looking west](https://commons.wikimedia.org/wiki/File:East_Coast_Road,_Singapore_%282025%29_-_img_01.jpg),
    [east](https://commons.wikimedia.org/wiki/File:East_Coast_Road,_Singapore_%282025%29_-_img_02.jpg),
    [corner](https://eatbook.sg/328-katong-laksa/) and
    [mall](https://asianprimeproperties.sg/property/roxy-square-shopping-centre-5/)
    guide this reconstruction; no photographs included. Fronts and fixtures
    are illustrative. Parcel geography © OpenStreetMap contributors,
    [ODbL 1.0](../../streets/README.md).
- [Roxy Square footbridge](katong/roxy.json) · `art.overpass`, independent
  of the café. The [span](https://www.openstreetmap.org/way/45066511)
  and connected stair and landing ways are © OpenStreetMap contributors
  (ODbL 1.0). Rises, treads, glazing and roof are estimates. Two street
  stairs meet above the cycleway, then cross East Coast Road to a folded
  descent. The east stair is the street-level sharing entrance. The
  published client retains its reviewed fit. Changed contacts need a
  new reviewed walk and matching relay; test variants in private Solo.
- [Marina Bay circuit](marina-bay/bay-tour.md) · `art.bayTour` in World
  dev.107+ selects the Solo ride from Merlion Park. Requires the launch
  fleet. Shared visitors rejoin on foot after the tour.
- [Changi Point and Pulau Ubin](city.json): `/sg/changi-point` and
  `/sg/pulau-ubin` open at opposite jetties. Use the nearby action to sail.
  `/sg/ubin-village`, `/sg/pekan-quarry` and `/sg/chek-jawa` are on foot.
  Mapped shores, paths and footprints; interpreted decks, trees, boats
  and kampong fronts. The crossing is scenic, not a timetable or navigation
  chart. Keep the channel clear of the sandbar west of Changi Beach.
- [Christmas at Bayfront](places.json): `/sg/christmas` looks northeast
  from the Red Dot end of the event ground towards The Shoppes. This is
  an original December fair, not a survey of any one year's installations.
  `visit.winterFair` in [city.json](city.json) selects the whole Solo edition.
  `/sg/christmas-walk` faces the light tunnel from Olympic Walk. Follow
  five gold stars past Gift Stack and Reindeer Rally to the market. The
  second, green route passes between the wheel and rink. Keep both spurs,
  the central lot and the entire public deck open for pedestrians. The
  fair changes contact. Use walk-v26 or the matching later walk, never v25.
  Use **E** or the action prompt to play at the booths (also ring toss and
  snowball alley in the main aisle) or skate inside the rink. The choir is
  visual. Omit the field, both places and their featured references together
  for a non-festival selection. Do not switch on a date boundary.
- [Red Dot](marina-bay/layout.json): `quay.museum` follows the first-to-last
  outline edge. Keep the door pair clear, the frit inside the frontage,
  and each solar inset within its crease. Check pleats and café parasols
  from the promenade and the distant roof from across the bay.
- [Promontory](marina-bay/layout.json): `quay.plaza` owns the shade sails,
  fans, planters and van. The serving side faces positive local Z.
  Preview the [mirror, door and hatch](art/details.json) at `promontory`.
  Check both doors, the seven tubs and the open space under each rotor.
- [Riverfront](marina-bay/layout.json): pair `riverfront.merlion.carving` with
  `quay.fitout`. Parts use metres along the jet, across the face and up.
  Edit `vane.ribs` for the fins and `fringe.near` / `far` for the mane;
  repaint via `merlion.palette`. Check both densities from the park and
  telescope. Keep the plinth dry, the splash beyond the open pier and
  the seating steps clear of both diagonal paths. Keep `park.guard`
  rails in [level, depth] pairs.
- `quay.fitout`: stack the viewer column from the ground and close the
  barrel at the lens. Order bench legs along the seat. Check every seat
  and viewer approach, Red Dot chair and parasol clearance, and both
  boardwalk rails after editing.
- `city.json → art.lettering`: hotel, garden gate, fort, airport,
  crossing panels, shops and entrance. The departures board is illustrative,
  not a timetable. Keep line order and spacing. Preview at the affected site.
- `city.json → art.palettes`: 32 named groups, including the promenade,
  terminals, gardens, stalls and Shoppes. Edit `#RRGGBB` values in place;
  keep swatch order and lengths.
- [City](city.json): street and bus selections, SVY21 grid, map labels,
  reviewed way groups and component references.
- [Layout](layout.json): ordered Marina, reservoir and coast paths, shore
  furniture, flyovers, gardens, Helix, MRT exits and simulated bus timing
  (not a timetable). The reservoir spur and Customs House arcade affect
  through paths.
- [Marina Bay](marina-bay/layout.json): waters, bridges, the quay, Sands and
  gardens. The [parkway](marina-bay/east-coast-parkway.json) and [Shoppes](marina-bay/shoppes.json)
  have separate traffic and indoor profiles. Keep [waterfront art and
  survey](marina-bay/waterfront.json) aligned with the selected layout and packs.
- [Downtown](downtown.json): frontage and entrance survey.
- [Coast](coast.json): the layout names this adjacent survey explicitly.
  Keep the 638 mainland vertices from index 906, all 697 park vertices
  and the trimmed 271-point walk in pack order. Pair open shelters with
  their original rings; reserve the dog lawn and Marine Cove slides.
  Review Parkland Green and Lagoon Food Village outlines, serving edges,
  signs and roof spans together. Menu lettering is illustrative.
- Coast 3–6: `furniture.landing` is walk index 172, the Bedok Jetty root.
  Do not move the survey for a design change. Check signs, shade and
  both shelters against the full walk and pier, not just its vertices.
  In `track`, lamps, inland tree forms, seaward seats and fallback palms
  repeat independently from station zero on each cycleway. A blocked
  seat can fall back to a palm; `none` does not force a clearing.
- `shelter.posts` gives circle radius, column radius and top in metres.
  `contact` pairs radius with height; `camera` gives half-span, bottom
  and top. Keep the roof aligned with [parkDetails](art/drawings.json).
  `seated:false` omits only the central table. Table rows give offset,
  height and half-depth; keep an open aisle to the posts.
- Coast 4–6: [Parkland Green and Lagoon Food Village](coast.json) use
  `fronts` triples [edge, signed count, first]. Count forward from the
  first survey vertex, starting at zero. Positive counts are cafés or
  stalls, negative counts are screened shop windows. Leave walls out.
  `first` starts the canvas, lettering and display cycles independently
  of map coordinates. Keep one `stall.service` entry per dish.
- Set the recess depths in [hawker](art/drawings.json). `arcades.return`
  adds clearance at both ends. Café lamp positions, trough and bar
  lengths and the stall display split are fractions of a bay. Keep
  counters inside the measured building. Check both sides of the
  market and the rising terrace roofs on a matching local Solo build.
- Coast 5–6: [Marine Cove](coast.json) uses `playground.structure`.
  Tower tiers are [top, finish] from the ground up. Match the posts,
  contact and roof to the last tier. The two runs go against and along
  the axis respectively. Each starts inside the tower, drops by `rise`
  and ends at `landing`. Give increasing support fractions ending at 1.
  Keep both slides on the mat, inside the play clearing.
- In `planting.landscape`, `border.forms` cycles over the fixed shade
  trees. Radius and flower cycles restart at each trunk. Keep the beds
  outside the 15 m dog lawn. `scatter.mix` pairs increasing cumulative
  shares (last 1) with tree forms 0–2. Scale is [base, spread].
  Check fetch, both walking directions and the cycle crossing after edits.
- Coast 6: pair [marine](coast.json) with [strand](art/drawings.json).
  `sand.lip` and `wet` give the mean distance followed by amplitude and
  frequency pairs (sine, cosine, sine). Keep `bands` ordered from wet
  edge to dry sand. `granite.pace` gives first offset, minimum step and
  spread; each layer gives offset and size as base/spread pairs.
- Keep the 76 m channel clear of station centres. `formation.jitter`
  is a base fraction and spread within each spacing interval. Use
  radians for swing and heading. Fixed vessels must clear the shore,
  pier and channel; generated rows skip the channel. Do not move the
  mainland survey to adjust a silhouette.
- Sailboat deck and rig heights use local grade except the submerged
  hull offset. Ships scale about sea level. `hull.flare` gives keel
  and belt fractions; `bridge` serves both tanker and cargo sections.
  `cargo.hold` gives forward end, bridge gap and target pitch in metres.
  Check sails, both ship types and the view from the hammerhead.
- `scene: estuary`: [Estuary 1](layout.json) pairs local stop IDs and
  both reviewed walk destinations with window ranges, path widths, road
  finishes, audience offsets and telescope limits.
  `walks` selects court destinations; `guides` selects the local place
  shown on the map and shared for each walk, not the area entrance.
  Keep the trail suffix decorative and never infer access from paint.
- `estate: "apex"` in [layout](layout.json) pairs the [selected walk](walks.json)
  with the [Monsoon exterior](../../library/monsoon/exterior.json) and
  [Apex garden](../toa-payoh-apex/garden.json). Keep all three estate
  fields in the Toa Payoh area. Edit the city design without rewriting
  the standalone [Reader 3 court](../toa-payoh-apex/court.json).
- Exterior dimensions in metres. Ground rails: height above grade,
  outward offset, bay fraction, thickness, depth and finish. Plate
  digits: side offset, rise, stroke, horizontal and vertical lengths.
  Slats and crown posts use increasing fractions of opening height
  and wall span respectively. Skip both sides of the 262–263 join.
- Garden `starts`: zero-based Monsoon bay offsets in block order.
  `tile` is a half-width; `path` is full width. Bed and rim pairs give
  centre height and thickness. `contact` and `trunk` give half-width
  and height. Tree forms and heights cycle independently after removing
  beds near streets. Recheck the 166 m garden walk both ways, including
  its start clear of the Lorong 6 cycleway.
- Use way IDs, not street names, for `groups.scenic` (waterfront walks),
  `promenade` (Marina cycleways) and `coastTrack` (East Coast cycleways).
  A way can also carry a separate deck role. `trails.coast.ends` starts
  beyond the western bollard and stops before the eastern building.
  Bedok Jetty follows four directed footways. Keep the approach joins
  at indices 3, 4 and 6, the last node at the centre of the head, and
  the short cycleway stub at its original end. No access via the stub.
- [Changi](changi/airport.json): preserve all 11 directed SGC2 walls and source
  heights. Keep both T1 cuts, one public floor and the closed gallery glass.
  Hall widths are half spans. `aisle` selects setbacks and furniture pitch.
  The north and south walks end on opposite sides of the Rain Vortex.
  Review the 23 roof courses with the pool, stepped gardens and Skytrain
  clearance. Aircraft, interiors and waterfall are illustrative, not
  surveyed plans, live data or real-world directions.
- Check `marina.shoppes.bridge.groundFrom` at the garden steps so the
  ground-floor walk never picks up the roof above it.
- `coast.beach`: sand and granite spans on the original mainland ring.
  Check both axis marks, the lagoon gaps and the approach to Bedok
  Jetty. `coast.anchorage` places illustrative ships and sailing boats;
  keep the rows outside the jetty channel. No shipping or navigation data.
- `downtown`: match Lau Pa Sat’s roof spokes and the Buddha Tooth Relic
  Temple’s first edge to the selected SGC2 outlines. Keep the eight
  spoke indices in ring order. These ODbL anchors
  bind two Structure 1 models. Review the market ridge and finial against
  their camera clearance, and hall setbacks against the eaves.
  Match the full ION podium and upper volume; the screen follows the
  podium. Check both Customs House arcade ends and the five MRT exits
  against their pavement. Raffles Place I uses the narrow side opening.
  No stair access. Chinatown shutters interpret low frontages.
- [Inland](inland/survey.json): keep the six park and six water rings, 25
  building outlines and six ways in [pack order](../../streets/README.md)
  (ODbL). The reservoir circuit and both banks use original SGR1 positions
  before walking offsets, without the repeated closing vertex. Node 56427
  joins the Zig-Zag Bridge and pavilion spur. Preserve the fork and both
  Fort Gate portal vertices. Planting, species and the nine course profiles
  are illustrative; never infer access from them.
- `hill`: estimated Fort Canning terraces above the surrounding streets,
  not a surveyed elevation model. Keep the Tree Tunnel on a level bench,
  the reservoir summit enclosed and the two greens clear of planting.
- `estuary.activity.journey`: telescope sight order, stage entry
  (artist offset, audience spread and setback), gallery and crossing
  views, hill and garden routes. A leg keeps whole segments in
  [min,max) metres along its axis. Reverse travel follows the same
  line. Zero half-width uses the mapped width on a single way. Exclude
  the covered stair anchor and the southern turn onto the service road.
- `fort.assembly`: keep the ordered ODbL ways with both stair landings,
  passage approaches, Green and garden. Stair apron and branch are local
  XZ metres from the well. Arch profiles: inner/outer half-width, top,
  camera headroom. Negative moulding starts are relative to the crown.
  Portals use fractions along the garden axis. Check the full climb,
  masonry contact on both sides, verge planting and summit roofs together.
- `reservoir`: MacRitchie shoreline and park keys, woods and planting
  areas. Dam endpoints follow the mapped way; ramps, cross-section,
  spillway and rest stops are estimates. Check both approaches and the
  bandstand turn on the Zig-Zag Bridge after changing these inputs.
- `lakeside`: illustrative Bukit fairways, trail signs, draw-off tower,
  Paddle Lodge, sheds, planting, launch and boats. Keep the greens in
  the course clearing and the bridge approach free of lilies. The jetty
  and boats are scenery, not new accessible decks.
- `lakeside.assembly`: pavilion radii in metres, rotation in radians,
  open edge counted from zero, deck half-run/half-width along the spur.
  Keep the support corners inside the post ring. Spillway walls are
  offsets from the crest station. Tower rows: radius, top, thickness.
  Fingers run out from the pier spine, bays along the first lodge edge.
  Bunker extents share the exclusion outline. The woodland seed covers
  the course border, forest and lawn in order, not the boats or lilies.
- `fort`: match the historic buildings to their original footprints.
  Review Fort Canning Green, the Gothic Gates, the reflecting pools
  and the Raffles Garden landmarks together with the hill and paths.
- `botanic`: match the gardens and five lakes before placing the stage,
  bandstand, Burkill Hall, Tanglin Gate, sundial and lake details. Leave
  Palm Valley, the orchid arches and wetland approach open.
- `botanic.bandstand.pavilion`: Garden Pavilion 1. Keep way 171984349
  in SGR1 order from the steps eastwards (ODbL). Neither the ornamental
  stair nor the deck grants access. The octagon and timberwork share
  radii, member sizes and counts with [symphony](art/drawings.json).
- `base.steps`: count, start offset east, run, half-width, first height,
  drop and riser depth in metres. `frame.panel`: end fraction of a bay,
  upright count, top and rod radius. Keep the closing bay free of rails.
  Roof boss and spire give radius, bottom and top above grade.
- Station zero faces east. The hedge skips it; the flower border starts
  and ends `gap` stations away. Keep the forecourt clear of scattered
  trees. Tree radius and height use base/spread pairs. Edit `trees.seed`
  for the ring, not [garden.seed](inland/survey.json) for the surrounding park.
  The latter continues the original sequence after nine accepted trees.
  Changing the lawn, forecourt or border clearance affects park planting;
  recheck the wider garden and both directions of the approach.
- `botanic.stage.concert`: Concert 1. In [the gardens](inland/botanic.json), `lake: 1`
  selects the second lake. Keep the complete shore footway 173623407
  and all four Palm Valley service ways in SGR1 direction (ODbL).
- `canopy.bays` runs front to back; `panels` in [symphony](art/drawings.json)
  runs across the span. The drawing also serves the Bandstand. Order
  `bands` by panel row. Lights: band, interval, radius, lower and upper
  drops. For stays on each side, `first` and `step` give the start and
  increment across and along the stage in metres. Riser `width` gives
  initial half-width and loss per step. The fern and lily `bank` applies
  only to the selected lake.
- `palms.cycle`: outward shift in metres and height scale per accepted
  bed. Zero scale skips the palm but keeps the bed and random draw.
  Recheck shifted roots against paths and lawn. Changing `offset`,
  `setback`, `gap`, `clear`, [garden.avenue](inland/survey.json), avenue limits,
  valley or park seed can replant the wider garden.
- `botanic.walk`: Garden Walk 1. Keep the nine full [ways](layout.json)
  in SGR1 direction (ODbL); write the sundial closing node only once.
  Use the exterior hall approach, not the path through the solid hall.
  Tanglin's two footways meet between the pillars. The barrier beyond
  the gate remains closed. Keep bridge flags on the Ginger Garden,
  Rain Forest and Learning Forest walks.
- Space orchid arches from the start of way 528905428, using
  [garden.arbor](inland/survey.json) and segments starting inside `arbors`.
  `half` is the distance to either post axis. `post` gives collision
  radius, contact height and timber height; `arch` gives spring height,
  rise and distant rib radius. Check both post rows against bends.
  `flowers` gives near sprays, near blooms and distant blooms per spray.
- `veranda.hall`: upper floor, eave and solid height. `cottage`: eave
  and solid height. Both share plan scales (wall, eave, ridge), post
  spacing and roof rise. Check the roof against each solid height.
  `houses` controls glasshouses, shelters and galleries.
- Gate posts use signed metres along the gate axis, radius and height.
  The second and third flank the pedestrian opening. Dial tiers give
  radius, top and depth. Keep the dial contact clear of the whole loop.
- `ponds` selects the Ginger Garden pool, Swan Lake and Eco-Lake.
  `falls.jets`: count, start offset, throw and lateral variation. Keep
  every splash in the pool. `flock` shapes the bronze group; `birds`
  shapes both swimming pairs. `bank` applies outside Symphony Lake.
  `borders` changes flower geometry, not bed locations. Changing palm
  probabilities in `trees` can replant the park; height edits do not.
- `marina`: review Olympic Walk, the Merlion, Sands, Bay South, the Barrage
  and Kallang together. Match shoreline marks, Shoppes and Riverside
  frames to SGC2. The bridge follows SGR1 except inside the hotel. Keep
  the roof landing, garden stairs and exterior door edges aligned.
- `marina.sands.rows`: complete directed palms and garden ways from
  [SGR1](../../streets/README.md) (ODbL). Timber reuses the first quay
  run. Keep station order, planting setbacks and the open boulevard axis.
  In `gardens`, review canopy and sign orientation, event court inlays
  and the low planting belt. `helix.approach` sets the waterside rails,
  paving width and both end pads; no extra paths or platforms.
- `marina.quay`: keep the eight museum corners, timber bends and both
  piers in [street-pack order](../../streets/README.md) (ODbL). The first
  pier leaves timber vertex 8 directly. The other uses only the last
  stair link from vertex 14, not the approach through the plaza.
- [Waterfront](marina-bay/waterfront.json) → `survey.basin`: 448 directed SGC2 points.
  The Promontory walk follows indices 8 to 0 in reverse. Preserve the
  finer walk coordinates. Merlion Park uses 389–397; leave the jet clear.
- `shore.styles`: shelter roof, seat offset, tree rows and bloom colours
  for eight paths. Each bank’s `shelter` selects cover, benches and
  cycle racks in local metres. Keep all five profiles, the signed way
  stations and the tree clearances. For a private open stop, set
  `stadium.shelter` to `{"schema":1,"covered":false,"benchX":[-1.24],"rackX":[]}`.
  Check way 358462369 at −696 m: the left bench stays solid on the
  same pad; the posts, second bench and racks leave no contacts.
  Reselect the complete district with a compatible worker, not a finish edit.
- `terrace.section`: positive offsets face the water.
  Keep the four telescope approaches and seven bench stops clear of the
  steps. Canopies, stalls, furniture and planting are illustrative.
- `marina.shoppes`: preserve all 65 shell, 11 podium, 76 Rain Oculus and
  six atrium vertices in [SGC2 order](../../streets/README.md) (ODbL).
  The reversed Event Plaza edge fixes the station and inland axes.
- `gallery`: keep the straight 14 m escalators between crossings
  with 2 m flat approaches. Check both stacked flights, the lift on all
  four floors and the 32 m roof escalator. The interior is an estimate.
- `design`: vault, shop spacing, display, boats and signs are illustrative.
  Keep boats on straight wet reaches. In `transfer.lobby` the first point
  is relative to the frontage; the rest follow the curved aisle.
- [Concourse 1](marina-bay/shoppes.json): each `doors` bank gives relative widths
  and a stack in metres. For example, `[[2,3],1]` moves the theatre pier
  to 40% of the opening. Check both sides, the camera and the central
  approach around Rain Oculus. Move the lift station, left and right
  together; keep the turn clear from each landing through the roof.
- Set the street and wing shop cycles separately. `shops.rows` offsets
  the two sides from B2 up. Keep arch ties and lights below the vault.
  Place roof pots on the ±9 m edges. `court.windows` divides 12 bays
  across three survey facets; keep both bridge openings clear.
- `bridge`: follow eight directed SGR1 links and the indoor gap (leg 2).
  Check the roof overlap, hotel opening, 17 steps and level landing. The
  last footway has grade 1 but no bridge flag. Keep the route below open.
- `marina.riverfront.merlion` supplies the plinth, mirrored sculpture parts,
  palette and jet. Local metres run along the jet, across the face, then up.
  `marina.terrace.stages` places performers and their audience on the quay.
- [Fleet 1](marina-bay/fleet.json): illustrative circuits, not navigation
  lanes. Keep crews between Merdeka and Sheares, sails east of the Flyer
  channel and launches inside the bay. Check each turn on the water.
- [Waterscape](waterscape.json): check the three Sands towers and lit
  roof from Merlion Park, the western skyline from the opposite bank.
  The first three zones extend the view from the Promontory, Kallang
  and MacRitchie. The last two thin fog near Sands and the lawn.
  Keep `marina.water.coverage` for streaming even if you remove
  `art.waterscape`. Neither changes the shore or walking limits.
- [Places](places.json): 70 named entrances including the city. Put alternate
  spellings and terminal abbreviations in `search`, old URLs in `aliases`. Keep the
  waterfront and estate walk sources in their own districts.
- [Panorama 1](city.json): open the 1,900 m view on the Promontory
  layer, in windows with trails or within 855 m of the basin box.
  The estate uses the local view. In a Solo copy, add `apex` to
  `visit.panorama.walks` and set `visit.range` to 2,200. Enter and
  leave the estate overview; the long street view should return.
  Keep `waters:"none"`: reflections and boats have their own inputs.
- Keep the scenic loop, coast, bridge framing and public gallery entrance
  in `visit`. Floor cues and connector captions belong beside their
  layout measurements.
- Helix: 18 ordered SGR1 positions and four lookout ways, joints and
  far endpoints from the [street source](../../streets/README.md).
  Way 162525603 continues to the adjacent cycleway. Use only its
  bay-facing segment. Change all joins together if replacing the pack.
  The raised grade uses z; rail limits and winding frames follow the
  path. Check headroom, platform insets and camera openings at both
  landings and all four lookouts.
- Bayfront: the two carriageways, cycleway and footway follow nine
  directed SGR1 links. Keep the northbound ways in decreasing z order.
  The southbound three-lane segment widens into the four-lane segment
  over 45 m. Match widths and lane counts to the selected pack; grade
  limits, shoulders, supports and finishes are design choices. Check
  the waterfront paths below, not just the top of the bridge.
- Parkway: 51 ways and 188 links from the [street selection](../../streets/README.md).
  Keep the SGR1 node order, class, flags, grade, lane count and half-width.
  Use `route` for the authored height profile, not the map layer. The ECP
  bend stays above the Ophir slips. Channel supports use z stations; basin
  and Merdeka supports use x. Keep shore walks clear and check both decks
  from across the water, not just from the nearest approach.
- Marina Barrage: preserve all 86 lawn and 30 shade-roof vertices in
  [SGC2 order](../../streets/README.md). Bearing and rail indices refer
  to those outlines. The heights, fascia, column sizes, gallery setback
  and finishes are illustrative. Keep the waterfront arcade and cycleway
  clear beneath the roofs. Check the gallery wall and columns at ground
  level; the planted roof is not a new route.
- [Waterfront](marina-bay/waterfront.json) → `survey`: keep the directed SGR1
  paths and all eight SGC2 room outlines. The nine spillways share one
  continuous station sequence. Keep both Tanjong Rhu portals outside
  the footway. Preserve the Barrage (6 m) and Tanjong Rhu (4 m) deck
  corrections for the selected pack. Do not widen access onto the water.
- `survey.kallang`: check both stadiums, including the indoor hall’s
  3.1 m base and 47 m upper volume. The Riverside podium’s reversed
  rear edge locates the entrance, beds, sign and planting. Keep the
  turning loop, park footway and views from the other bank clear.
- `art.waterfront.bay`: 17 directed [SGC2 outlines](../../streets/README.md)
  (ODbL), including the two overlapping podiums and both Esplanade
  shells. Keep the Sail heights, Flyer's long edge and Fullerton
  colonnade indices aligned. The crowns, lantern, glazed entries and
  shop details are interpretations, not new floors or entrances.
  `shops.shopfront` sets the finish cycle, courses and column dimensions.
  The arcade follows the selected edges; each post stays under the ledge.
  `hotel.mouldings` follows the column mask. `flyer.frame` sets the
  rim, braces and cabin section; keep four divisions per car.
  Check the Link Mall approach outside the glass. Keep `podium.clearance`
  around the awning projection and underside. Check `screen` against
  the tower heights from both sides of the bay.
- [SkyPark](marina-bay/skypark.json): match the three tower outlines and 35-point SkyPark
  to the Promontory walk. Each `first` is the zero-based SGC2 index
  of the walk ring’s first vertex. Keep the 193 m bearing and 207 m
  roof separate. The deck does not obstruct the paths between towers.
  `cladding.ends` and `dividers` join [rail, along, normal] points in
  metres. Use 0 for front, 1 for back. Keep offsets within one room
  width and the fin depth. Override a tower’s `lobby` or a lookout’s
  `room` locally. Keep the deck rail and pool edge continuous and the
  observation bow clear.
- [ArtScience Museum](marina-bay/skypark.json) → `museum`: retain the drum at
  the surveyed forecourt centre. `shell.flare` varies reach with
  gallery height. Check both skins, the skylights and the open path
  underneath. Section edits need a new reviewed selection.
- `art.waterfront.pavilions`: preserve the entry axes, six crown
  points, vault pairs and the Flower Dome and Cloud Forest arch cuts.
  `doors` shares the vestibule frame across the sphere and crystal.
  Set the plinth, raked glass, atrium courses and kiosk skirt in their
  own sections. Kiosk posts stop at 240 m from the first survey point.
  These changes need a matching selection, not just a paint preview.
  `vault.roof` and [the gallery vault](marina-bay/shoppes.json) share a barrel
  section. Only the gallery adds a skylight. `arching.frame` sets the
  rib offsets and ties. Review both sides of each conservatory from the
  water and at its sill. Judge bow and fan against the full arch, not
  the outline’s vertex count. Set the below-grade depth in
  `arching.sillDepth`. The four shelters share `shelter.section`:
  keep the projecting rim below the contact height and overlapping
  the wall head.
- [Grove 1](marina-bay/waterfront.json): keep the 23 SGC2 rings in 15 groups.
  Set each stem’s height, radius (metres or fraction of the widest
  foot), tint and optional observation deck directly. Leave one ring
  per group without `plinth`: it carries the stem. Preserve measured
  `sourceHeight` even where it differs from the illustration.
  The other three Supertrees have explicit feet inside the Golden Garden
  path loops. Keep the north and south stays on their respective crowns.
  Match all three loops and the Skyway to SGR1 in travel order.
  The 22 m Skyway is scenic; keep the ground paths below open.
  Rail pairs are rise and thickness in metres; stay pitch counts samples.
  `lattice.frame` and `gardens.canopy.frame` repeat one sector. Name
  joints by spoke pitch, radius, height and optional wave. Use absolute
  metres, a radius scale such as `["stem",0.84,0.3]` or a height fraction
  such as `[0.65]`. Keep infill in `web`, after the planting. Check both
  spoke counts, gold and ordinary crowns, the main deck and the open court.
- [Garden furnishing 1](marina-bay/layout.json) → `gardens.furnishing`: keep
  the planted island clear of both the landing and the turn to Dragonfly
  Bridge. Sign elevations are above grade. Tree pairs are min/max heights;
  border radius and height pairs are mean/amplitude. Each `mix` entry
  sets the leaf colour and whether it flowers. Spray triples give lift
  from the bed, reach and leaf count. Recheck the walk in both directions.
- `city.json` → `art.waterfront` contains the illustrative sections,
  finishes, balcony rhythm, planting and lighting. Check pole contact
  beyond the visible light range, including East Coast and Bedok.
- Build with `alaya-world --workspace <singapore-root> city singapore`
  (local World with Airport 9 and Grove 1 support). Review the returned JSON;
  do not commit exports here.
- Way selections, footprint keys, corrections and derived positions follow the
  [street source and ODbL terms](../../streets/README.md) and
  [walk notices](../GEOGRAPHY.md). The editorial labels, camera framing
  and design parameters describe the existing Ālaya experience; not
  surveyed dimensions, a grant for new art or a public arrival decision.

## Landmark and visit design

The airport frame and public aisles stay in [changi/airport.json](changi/airport.json).
Edit concentric roof courses, pane cadence and frit, concourse, landings,
balconies, planted terraces, water curtain, guideways and train placement
in [Jewel](changi/jewel.json). Heights and radii are metres. The roof switches
detail independently of the floor, bank and pot collision rings.

**Airport 10 · terminal fitout.** [Changi](changi/airport.json) owns four
surveyed halls. Keep T1 first for the covered approach. Match each
`place` to its interior in [fitout.terminals](changi/fitout.json) (schema 2), not by array
position. Hall IDs select the four [concourse signs](city.json).
Each threshold is [0,0]; +z points inside, x across the frontage, in metres.

- `entrance.gap` gives signed jamb positions. Match T1 to the passage.
  Keep the centre 10 m clear. Set `canopy.reach` outward, `pitch` across
  the ceiling and `drop` for camera clearance below it. Keep T1’s window;
  allow at least `row + 3` m behind the other aisle stops for planting.
- A bay lists [fixture, dx, dz]. Place it in a wing’s `runs` with
  [bay, [[x,z], …]]. A side of −1 mirrors both x and dx. Order matters.
  Use a single side for the rear pot. No legacy row or column pitches.
  To try a new layout, change T1’s second waiting anchor from [6.8,52]
  to [24,52]. On **both** sides check that the old row clears and the
  new seats block walking. Check the suspended displays from below.
- `tower.flutes` indexes the shaft ring; ledges give [height,radius].
  Give each stand a bridge or `null`. Each bridge lists two x offsets
  along the apron edge, then two [x,z] pairs in aircraft coordinates,
  flattened. Gear and doors use the aircraft frame. Check from the
  viewing gallery. The apron stays closed.
- [Assemble a local city](#assemble-a-local-city) for layout changes.
  Walk each entrance both ways. Check the T1 passage through to Jewel.

**Jewel · Hall 1.** Edit `rooms[0]` in [Jewel](changi/jewel.json). Keep its
origin [0,0], axis −1, 112 bays, two doors, T1 passage and pool. The eave
sets the walking floor; the spring meets the first wall ring. `parts` is
draw order. Use each kind at most once. Edit the shape under `model`,
the plant rows under `beds` and the crystal link under `mounts`. Use
integer RGB or declared slots for part paints; frit takes a hex colour.

**Try a second hall.** In a local draft, append the entire
[lantern pavilion](examples/lantern-hall.json) object to `rooms`.
This original design is a fictional example, not a surveyed building or
part of the selected city. Keep the annex within x = 12…60, z = 86…101 m,
off the bowls and at most 12 m high. Use a perimeter and optional aisle. Walk
from (32,84) to (32,99) and back; check the posts, pots and hanging lamps.
[Assemble a local city](#assemble-a-local-city) for physical review.
Adding, removing, moving or reordering parts is not a paint preview.

**T1 passage**: local [x,z] from the T1 threshold, +z
toward Jewel. Keep the 16 × 54 m limestone finish on existing ground.
Leave the middle 10 m clear and fit beneath the 5.58 m road soffit.
`porcelain` owns both the visible edges and the six barriers. `fascia`
and `skylight` share overhead 0, not a second floor. Change placements
in `at`, not in a client loop. Recheck the route both ways after edits;
geometry needs physical review even when the street packs are unchanged.

**Concourse and galleries**: keep the T1 passage above.
Edit the plaza, planted caps, signs and repeated gallery members in
[Jewel](changi/jewel.json), not `drawings.atriumDetails`.
- `plaza` → `model.groups`: each bowl moves its edge, soil and tree rows
  together. Keep the central 16 m free; do not overlap the floor or a
  neighbouring bowl. Tree slots 6 and 1 are the small and central plants.
- `perimeter`: 112 bays around the walking floor regardless of roof detail.
  Ring 1 meets roof course 16. Spans [54,4] and [110,4] omit four wall bays
  at each door; the latter wraps through zero. Only elevated courses cross
  the gaps. Check both entrances at both distances after edits.
- Use RGB integers or the shared Jewel paint slots, plus `boutique` for
  gallery members.

**Planted banks**: edit the `strip` part.
- Each of 33 stations joins [front x,z] to [back x,z] in metres from
  (−1,5). The west placement mirrors x. Five steps cut each station at
  increasing fractions; move the edges to change both planting and contact.
  Stay inside the inner gallery, outside the central 16 m and more than
  6 m beyond the pool. No access over the beds.
- Runs [0,12) and [17,32) leave cells 12–16 open above the low ferns.
  Slots 3 and 4 are canopy, 6 is understory. Keep each placement’s seed
  to preserve its scatter when the spray or the opposite bank changes.
  Change foliage and bloom colours without changing the leaf count.

**Rain Vortex**: edit the `basin` part.
- Keep the 14.2 m pool radius on the first two rim courses. The same
  96-sided edge supplies the barrier, lip, skirt and 48 post locations.
  Inlays sit at grade. Neither the ledge nor the basin is walkable.
- Fall rows [height, radius] start in the water. Match the 5.5 m opening
  at 40 m on the last span, not only at its tip. The centre follows the
  first roof course. Check both roof densities, entrances and pool paths.
- Each spray group owns its seed, sheet count, spread, rise, foot and
  sweep. Keep water and seat paints on the part.
  Geometry, including the spray pattern, needs physical review.

**Skytrain crossing**: edit the `trestle` part. [Drawing](art/drawings.json)
profile 4 keeps only the flower details.
- The decks at z = −4.3 and 0.45 m share a span, level and rail section.
  Keep the decks and their camera margins clear of the water curtain.
  Only the four pier loops block the floor. Move each pier with its
  braces, outside the central aisle and the 6 m pool orbit.
- The car row centres on deck 1. `load.bounds` must match the Skytrain
  [detail](art/details.json); 9 cm of window trim projects beyond each side
  of the body camera box. Move the row via `load.at`, not the model.
  Placement and clearance changes require physical review. No riding
  or walking on these decks.

**Roof and skywalks**: keep drawing profile 4.
- `roof` rings run from the oculus to the eave. Edit the [section](changi/jewel.json)
  with the pane schedule. Move `spring` with the zero-based gallery join
  if adding or removing rings. Keep this ring centred over the inner wall,
  the eave at the walking-floor boundary and the opening on the fall.
- `lip` gives rise, depth and paint. `lift` separates frit from the panes.
  `ribs` gives drop, paint and visibility (near, both or none). Keep both
  densities within 6,144 quads each. Review both entrances at both distances.
- `detail` → `mounts.at`: translate the crystal link by [x,y,z] in metres
  before mirroring x by the fourth value (−1 west, +1 east). Match
  `bounds` to the [model](art/details.json). Keep the links overhead, off the
  central aisle. No new walking surface. Geometry changes need physical review.

The three quay stages in [Marina Bay](marina-bay/layout.json) choose their songs by
ID. Climate, score order and place captions live under city → visit.

## Edit a mounted model

[Local details](art/details.json) contains our original Skytrain car, crystal
link, departure seats, copper drops and blossoms. Change the car once for
all three positions. For example, change the depth of a stripe rim from
0.26 to 0.32 m. The guideway and the camera box do not move. The terminal
ceiling, wall and pendant arrays are composed in [changi/airport.json](changi/airport.json);
the apron remains closed.

The same file owns the seven Fullerton dormers, roof lantern and twenty
Marina Barrage lights. Edit the shared drawing, not the placements in
[marina-bay/waterfront.json](marina-bay/waterfront.json). For example, change the lantern’s final
tip height from 46 to 46.4 m. Detail 2 supports textured drums and separate
lids. Keep the version, bounds and surface budget fixed for preview.

Use [drawings](art/drawings.json) for regional visual profiles and the matching
palettes in [city.json](city.json) for finishes. Keep rail and lifebuoy
dimensions separate from mapped access and shore joins. City-side
Promontory and Apex finishes do not change standalone walk identities.
Keep `art.fleet.launches` with Marina Bay and `crews` and `dinghies`
with Kallang. Each lap owns its hull (stern to bow), paint, range and
speed. One team per colour. To omit a lap, remove it and its area path.
For still scenery omit all three paths and `art.fleet`, not the views.

### Marina Loop

At `/sg/marina-loop`, choose **Cycle → Wander**. [City](city.json)
selects `visit.cycle` independently of the guide. It follows the first
[Marina path](layout.json), not the Gardens branch. On cycleways use
5.5 m/s; elsewhere use 2.75 m/s at ground level and 2.2 m/s on decks.
Keep the four alignment offsets. Check the Helix turns in both directions.

`visit.riders` selects the Marina `promenade` loop and East Coast `coast`
track independently of `visit.cycle`. Riders keep left. Set the spacing
between riders (`step`) and route offsets in metres, speeds in m/s.

For walking only on the gold line, omit `visit.cycle` in a Solo copy.
This removes automatic lap guidance, not the bicycle, local riders,
walking route or access checks. Do not restore the old split pace fields.

### Bus selection

Keep the full network in the shared root. For a **local Solo** alternative
with World dev.121 and its client, work on a copy with the same licence,
street databases, guides and courts:

- For a short 400, move `art.palettes.coach` and `art/drawings.json`’s
  `coach` to `paint` and `drawing` in `service.json`. Convert hex colors to
  integer RGB. Set `schema:1` and `runs:[[2349854,967530661,967530660,410467385]]`.
  Link `service:"service.json"` from Layout 1 and keep the timetable
  and SGB1 pack. From **Walk → Bus stops**, choose **03381 · The Sail**.
  Request **03391** or continue to **03331**. Simulation only.
- For no departures omit both coach entries, `layout.service`, `layout.bus`
  and `packs.buses`. Do not edit street markings, stops or shelter placement.
- The relation and platform IDs above follow the [street database terms](../../streets/README.md)
  (© OpenStreetMap contributors, ODbL 1.0), not the design licence.
  Reselect the whole district for either change. Neither is a paint edit.

### Finish edits

For finish edits, use the same dev.121 compiler and a portable Solo host
already built with the matching physical selection:

    alaya-world --workspace ../alaya-world-sg package singapore > "$work/sg.bin"
    bun --no-env-file --no-install "$host/serve.js" --city "$work/sg.bin"

Follow the printed loopback link. For model-only edits keep the model key,
place, bounds, slots, budget and placement unchanged. Review the envelope
and sight lines in both directions before proposing an edit. New placements
and physical changes need a new selection.

## Assemble a local city

Run the trusted World dev.121 CLI from outside the proposed checkout:

    alaya-world --workspace ../alaya-world-sg assemble singapore "$inputs" "$new"

Use approved local packs named by role and guide captures under
`places/<image-id>.jpg`. [City](city.json) pins the exact bytes. Captures
are Ālaya Solo views using the credited map, not covered by the source
licence. Do not commit the distribution, input binaries or captures here.
[Walk sources](walks.json) select the two local districts and notices.
