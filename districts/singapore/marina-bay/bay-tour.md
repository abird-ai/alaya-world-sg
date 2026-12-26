# Marina Bay · sightseeing circuit

[Route](bay-tour.json) · Singapore `merlion-park` · `sg-streets-v1`.

- Metres in SVY21 (EPSG:3414): X = easting − 28000, Z = 38000 − northing, Y up from local zero. `boarding.head` is on the public walk at the end of Merlion Park way 164881352 (about 1.2869367° N, 103.8547701° E), not in the water. Use the same waiting area on return.
- `path` is a closed centripetal Catmull–Rom course, starting broadside off the southeast end of the lookout. Cross towards the Esplanade, turn inside the Helix before ArtScience Museum, pass the Sands pavilions, round the south basin at Olympic Walk and return past Clifford Pier. Keep outside the [ambient circuit](fleet.json), clear of Jubilee Bridge, the fountain jet and both pavilion walks.
- `throttle`: elapsed seconds and fraction of cruise speed. Ease between orders, integrating distance over one circuit. The last two seconds are alongside. `sights`: elapsed intervals and [X, Y, Z] view targets for the Esplanade, Helix, Sands, glass pavilion, financial district, Clifford Pier and Merlion.
- Original, time-compressed sightseeing trip. The berth, boarding interaction, turns, timing and views are illustrative, not a surveyed landing, operating service, navigation chart or grant of access. No new walking surface.

## Inputs and rights

- Geographic data in the route: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Use the [Singapore street selection](../../../streets/README.md#input-and-rights), OSM France replication 7406991, 2026-12-09T00:30:03Z. Reference: Marina Reservoir relation 9542146, selected shore, paths, bridges and building outlines. Keep attribution and offer the machine-readable data on the same terms.
- Scenic choices, movement and view cues are original contributions under the repository MIT licence. Based on the local [bay layout](layout.json), [waterfront](waterfront.json) and [places](../places.json); no third-party tour track, timetable or imagery imported.
