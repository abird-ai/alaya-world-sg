# Singapore city selection

- [City](city.json): street and bus selections, SVY21 grid, map labels,
  reviewed way groups and original curved hotel / roof design parameters.
- [Layout](layout.json): ordered Marina, reservoir and coast paths, shore
  furniture, flyovers, gardens, Helix, downtown towers and MRT exits,
  Changi concourses and simulated bus timing (not a timetable).
  Keep node offsets and building cuts paired with the selected street packs.
- [Places](places.json): 68 named entrances including the city. Keep the
  waterfront and estate walk sources in their own districts.
- Build with `alaya-world --workspace <singapore-root> city singapore`
  (local SDK dev.8). Review the returned JSON; do not commit exports here.
- Way selections, footprint keys, corrections and derived positions follow the
  [street source and ODbL terms](../../streets/README.md) and
  [walk notices](../GEOGRAPHY.md). The editorial labels, camera framing
  and design parameters describe the existing Ālaya experience; not
  surveyed dimensions, a grant for new art or a public arrival decision.
