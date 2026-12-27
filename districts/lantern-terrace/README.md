# Lantern Terrace

Fictional Singapore design study, not a real building, public route or
access claim. Local Solo selection only. Keep it separate from the
overlapping Singapore selection.

Six hanging lanterns mark a colonnade with two open side doors. Twin
benches face the entrance. [Seating](leisure.json) uses their exact local
positions. Move the cue with the bench; a third number assigns a guest. Three planted banks flank the hall.
From `/lantern/front`, walk straight to the lift; visit the garden roof,
return and choose a bench. `/lantern/alcove` enters beside one seat.

At `/lantern/lotus`, walk north between the four forked pennants.
Circle the pearl and three rings of lotus petals. [Lotus Court](squares.json)
uses one [silk drawing](details.json) on opposing pairs of poles.
Keep the six palms, poles and 3.2 m plinth radius fixed when revising
parts or paint in the `lotus` area. No new floor or access.

From `/lantern/arch`, pass under [Jade Gate](gateways.json) and
follow five strings of amber bells south to the hall. One tiled bay,
no side wings or bridge. The two posts are solid. Keep the opening
and wire layout fixed when editing the [fan inlay and bell](details.json)
in the `arch` area.

At `/lantern/fair`, walk under the glowing ribbed lantern and five
strings of pennants. The aisle ends before the existing lift shaft;
enter the hall from the front. The [marquee](marquees.json) fixes two
solid posts, the panel and the crest’s camera box. Revise the text,
paint or [silk lantern](details.json) inside that mount, not its pose.

At `/lantern/bloom`, look west between the coral and saffron flowers
of [Coral Walk](borders.json). The `bloom` area tints the existing path
and sets two rows of shrubs 3.04 m from its centre. Keep the four
survey points and both junctions clear. Only the five colors can
change in place. No new contact, trail or access.

From `/lantern/turn`, follow Queen Elizabeth Walk between palms and
broadleaf trees. [Parkland](parkland.json) places two belts on the
mapped park, with a sparser canopy to the north. Keep the approach
to the hall, the turn and the skiff view clear. The trunks are solid;
changing the planting requires a new physical review.

From `/lantern/river`, look across the three covered skiffs. One Detail 3
model repeats with three silk colors. The skiffs sit on mapped water,
not the walk or the hall floor. Change the canopy within its mount;
do not move the boat or alter the entrance in a drawing edit.

From `/lantern/cart`, look across the six silk lights and spoked wheels
of a festival handcart. The [stand](stands.json) fixes its 2.1 × 3.5 m
footprint west of the hall. Edit the [cart drawing](details.json) within
its bounds; keep the entrance, lift and mapped walk clear. Stationary
scenery only, with no bridge or boarding dependency.

At `/lantern/kiln`, face the five clay storeys of [Kiln Court](masonry.json).
A turquoise coping rims the 25 m roof. The `kiln` area selects one
12-point wall by its first vertex. The finish is fictional; the outline
and placement follow the map terms below. Repaint the wall, coping and
roof without moving the building or adding an entrance.

From `/lantern/print`, look across the street at a painted sun and
layered waves. [Print row](rows.json) selects two 15 m walls by their
first survey vertices. One corridor alternates murals and striped
awnings; a second block uses awnings only. The façades are fictional.
They add no entries or walking surfaces. Keep the bounds and selection
rules fixed for paint edits.

Tap **Walk → Bus stops**, then search for **02061 · The Esplanade**.
[Two simulated services](service.json) leave this stop: 647 to After
Esplanade Station Exit D, or 961M via After Raffles Hotel to Opposite
The Gateway. Skip the wait, board and request a stop. These are short
sections, not real timetables. Repaint the teal and gold coach in place;
reselect to change trim, timing or route.

- Original layout, finishes, coach design, lanterns, gate, inlay, fair sign, cart,
  skiffs, lotus, flowers, pennants, names and text: Ālaya contributors,
  MIT. The [hall lantern](details.json) repeats at the [front piers](layout.json).
  Keep the approach and clearances when changing either.
- [Grid and pack identities](city.json): `sg-streets-v1`, metres east/south.
  Design height zero at street level. No court walk input.
  From `/lantern/turn` choose **Wander**. Follow the four mapped nodes
  on Queen Elizabeth Walk (way 465146572, pack nodes 110555 → 110470).
  The path guides movement only. Its border survey uses the same ODbL data.
  [Source and terms](../../streets/README.md): roads, context, detail,
  bus database and relation/platform IDs in `runs` © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright),
  [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), not MIT.
  Retain attribution and offer all four databases under the same terms.
- At the regional root, use World dev.119 and the approved pack directory:
  `alaya-world --workspace . assemble lantern-terrace "$inputs" "$new"`.
  This does not register a destination or authorize publication.

Local check: sector rejoin matched direct assembly. Desktop Solo verified
647 to Exit D and both departures after an offline restart at the stop.
Earlier checks covered
Kiln Court, Coral Walk, Lotus Court, Jade Gate, the mapped turn, walk in,
lift both ways and bench. Walking and height matched at 7,296 samples
around Kiln Court. All 1,197 walking samples along the flower rows stayed
clear; contacts, trees and guidance matched the unplanted version.
Masonry, flowers, petals and pennants, and river canopy edits reopened
offline with their respective rollbacks. No mobile, Live or public qualification.
