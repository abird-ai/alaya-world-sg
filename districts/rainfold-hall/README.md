# Rainfold Hall

A fictional shelter on the Singapore grid. Local Solo only. Select instead
of Lantern Terrace or Singapore, never alongside either. No real building,
public route or change to access.

- From `/rainfold/front`, walk between the two inner piers and take the lift
  to the 6.4 m terrace. Return to the west alcove to sit, or start at
  `/rainfold/alcove`. The [guest](leisure.json) uses the opposite bench.
- Four [pier mounts](details.json) share one [folded canopy](../../library/rainfold/pleat.json).
  Edit the leaf faces, veins and raindrop there. Keep their underside above
  head height. Solid piers, passages, benches and six planted banks come
  from the [landing](layout.json), not the canopy.
- Structural variation: raise the roof to 7.3 m, remove the pier at local
  x = 7 and its canopy at x = 2159, then omit the third value on the
  occupied seat. Recompile the entire district and review the new supports.

## Inputs and rights

World dev.120 from this regional root, with the approved roads, context
and detail packs: `alaya-world --workspace . assemble rainfold-hall "$inputs" "$new"`.
See [identities](city.json) and [survey sources](../../streets/README.md).
`sg-streets-v1`: SVY21 offset 28000, 38000; metres east and south.
The hall uses a fictional level site. `/rainfold/turn` follows Queen
Elizabeth Walk, way 465146572, pack nodes 110555 → 110470.

Original architecture, art and text: Ālaya contributors, [MIT](../../LICENSE).
Map databases and trail references © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright),
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), not MIT.
Keep the attribution and all three databases available under the same terms.
