# world-isolation

Owner: Ālaya maintainers and regional contributors · [Design](README.md) · [Index](../TODO.md)

## Current state

The [city source](../../../districts/singapore/README.md) contains real
surveys, layouts, finishes and drawings. [Monsoon](../../../library/monsoon/family.json)
serves four Apex blocks. Existing choices still depend on specialized
construction in the consumer. Preserve the established walks and stable IDs.

The [Marina launch circuit](../../../districts/singapore/marina-bay/bay-tour.md)
now selects boarding, path, timing and sight lines through `art.bayTour`
(World dev.107). Local Solo boarding and return passed. The published
selection still uses the previous walk-bound route.

World dev.108: [joined shop](../../../districts/singapore/katong/monks-brew-club.json)
and [Roxy overpass](../../../districts/singapore/katong/roxy.json).
The two stairs and the higher single glass approach ran on identical
Solo code with distinct support. Original mesh triangles and contacts
matched at three sample windows. Keep the shared selection unchanged.

World dev.109: [East Coast Road](../../../districts/singapore/katong/parade.json)
selects both frontages, paving, fixtures and contacts without opening
a shop. Tested a second frontage with two closed bays and a relocated
board. Both editions compiled twice using only regional and World inputs.

World dev.119: [Leisure 1](../../../districts/singapore/leisure.json)
selects park play, performances, seating and telescopes. A promenade
without performers omitted the three recordings. Lantern Terrace
changed seats and lift height on one installed Solo client. Verified
offline reopen and restoration. No change to the shared selection.

[Rainfold Hall](../../../districts/rainfold-hall/README.md) compiled in
isolation with World dev.120 and no new SDK or application provider.
One folded canopy, four mounts and a separate trail on retained
geography. Both versions passed the approach, lift both ways
(6.4 or 7.3 m) and west seat on desktop GPU Solo.
Same executable files before and after removing one pier and drawing.
No new survey, shared-room or publication approval.

World dev.121: [Kallang shelter profiles](../../../districts/singapore/marina-bay/layout.json).
The eight shade stations retain their chainages. Default equipment
matched the previous Stadium window. The open variant removed eight
contacts and one roof there; planting matched. Installed desktop Solo
and offline reversal passed. No new walking or Live grant.

## Remaining work

- [ ] **OW10.0 — Inventory.** Trace the Jewel and T1 references, original
  design inputs, survey evidence, assembly rules and physical dependencies.
  Distinguish measured data, reconstruction and illustrative scenery.
- [ ] **OW10.2 — Jewel.** Author the complete assembly and a meaningful
  structural variant using the same supported tool. Verify the covered
  link in both directions, column clearance, roof views, waterfall and
  closed galleries. Demonstrate reuse in a second hall or shelter.
- [ ] **OW10.3 — Changi and the bay.** Complete terminals, airside and
  transit scenery; then promenade, Merlion, museum, bridges, Sands,
  Shoppes and Gardens. Preserve landings, vertical travel, routes and exits.
- [ ] **OW10.3 — Remaining districts.** Move the rest of East Coast, Apex and inland
  assemblies with their planting, furniture and supports. Reuse local
  families rather than copying buildings. Retain existing physical limits.
- [ ] **OW10.4 — Local experiences.** Bind guide captions, entrances,
  viewpoints, stops, rides, activities and schedules to stable anchors.
  Keep simulation, input, camera behavior and passenger safety with the
  consumer. Bus candidates are not approval of a ride or timetable.
- [ ] **OW10.6–7 — Contributor proof.** Build a new district with a reused
  family, original landmark, planting, indoor connection, activity and
  walkable route. Preview, revise and roll back using unchanged tools
  and client. Recheck source closure, credits and independent recovery.

## Validation

Compare near and distant views, contacts, routing, camera clearance, map
order, movement, offline return and resource cost against the reviewed
selection. Keep device, public preview, publication and shared-entry
gates in the [regional plan](../../../PLAN.md). OW10 is planned, not passed.
