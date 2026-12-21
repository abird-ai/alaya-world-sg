# Ālaya World — Singapore

Community-authored world source for Singapore, part of
[Ālaya World](https://github.com/abird-ai/alaya-world).

**Status: island street network and two Solo walks.** The [first source studies](districts/GEOGRAPHY.md)
cover a waterfront loop at The Promontory, Marina Bay, and four residential
exteriors at Toa Payoh Apex. The application combines selected snapshots
in one Solo island at `/sg`. Source edits do not change a running visit,
publish content or enable automatic arrivals. [Rain Court](districts/rain-court/court.json) is a separate,
fictional exercise for testing the authoring tools.

## Contents

- [region.json](region.json): logical source identity and development owner.
- [sources.json](sources.json): remaining research candidates only.
- [Geography](districts/GEOGRAPHY.md): map inputs, local frames, rights and limits.
- [City selection](districts/singapore/README.md): places, guide, map and landmark inputs.
- [Street network](streets/README.md): national OSM transport, building and tree selections, compiler and binary layout.
- [Bus candidates](streets/README.md#bus-candidates): ordered platforms and lane alternatives for physical review.
- [PLAN.md](PLAN.md): ordered regional work and qualification.
- [library/](library/README.md): reusable model-source conventions.
- [districts/](districts/README.md): place and layout conventions.
- [CONTRIBUTING.md](CONTRIBUTING.md): contribution and rights boundaries.

## Development

With the local development tool `@alaya/world` 0.1.0-dev.53 and Bun 1.4.5,
set `tool` to the trusted standalone `alaya-world.js` and `region` to this
checkout's absolute path. No package has been published.

```sh
bun --no-install --no-env-file "$tool" --workspace "$region" inspect promontory
bun --no-install --no-env-file "$tool" --workspace "$region" build promontory
bun --no-install --no-env-file "$tool" --workspace "$region" inspect toa-payoh-apex
bun --no-install --no-env-file "$tool" --workspace "$region" build toa-payoh-apex
bun --no-install --no-env-file "$tool" --workspace "$region" build rain-court
```

Edit the [Monsoon palette](library/monsoon/family.json) for Apex, or the
paving in the [Promontory layout](districts/promontory/court.json), and
rebuild. The returned `exports/<root>.court` is an application preview
input; keep it out of Git. Readers 2 (waterfront) and 3 (residential)
use pinned local OSM layers, not live queries. Rain Court uses reader 1. Optional browser
control requires a matching local Solo app and explicit approval in the
preview tab. No automatic upload. See [Promontory review](CONTRIBUTING.md#promontory-review)
for the separate, opt-in PR workflow.
See the [layout and tool contract](https://github.com/abird-ai/alaya-world/blob/main/docs/COURTS.md)
in the central tools source.

The current central metadata checker can validate this checkout when its
source is available:

```sh
bun /path/to/alaya-world/tools/check.ts .
```

This optional metadata check is separate from compilation. Do not add a
floating package or sibling dependency to the regional checkout.

The application reads compiled data, not
this Git repository. The island map offers the selected walk and street
databases for download.

## License

New scaffold code, documentation and original metadata are MIT licensed.
The [Promontory](districts/promontory/osm.geojson) and
[Toa Payoh Apex](districts/toa-payoh-apex/osm.geojson) layers and the
[compiled street databases and bus candidates](streets/README.md) are
© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright),
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), not MIT.
See [sources and rights](districts/GEOGRAPHY.md#sources-and-rights)
for provenance, distribution obligations and the separately attributed
HDB comparison. Candidate URLs are not redistribution grants.
