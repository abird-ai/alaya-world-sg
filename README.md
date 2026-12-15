# Ālaya World — Singapore

Community-authored world source for Singapore, part of
[Ālaya World](https://github.com/abird-ai/alaya-world).

**Status: planned, not playable geography.** The [first source studies](districts/GEOGRAPHY.md)
cover a waterfront loop at The Promontory, Marina Bay, and four residential
footprints at Toa Payoh Apex. No public entry, publication or automatic
arrival. [Rain Court](districts/rain-court/court.json) is a separate,
fictional exercise for testing the authoring tools.

## Contents

- [region.json](region.json): logical source identity and development owner.
- [sources.json](sources.json): remaining research candidates only.
- [Geography](districts/GEOGRAPHY.md): map inputs, local frames, rights and limits.
- [PLAN.md](PLAN.md): ordered regional work and qualification.
- [library/](library/README.md): reusable model-source conventions.
- [districts/](districts/README.md): place and layout conventions.
- [CONTRIBUTING.md](CONTRIBUTING.md): contribution and rights boundaries.

## Development

With the local development tool `@alaya/world` 0.1.0-dev.2 and Bun 1.4.5,
set `tool` to the trusted standalone `alaya-world.js` and `region` to this
checkout's absolute path. No package has been published.

```sh
bun --no-install --no-env-file "$tool" --workspace "$region" inspect rain-court
bun --no-install --no-env-file "$tool" --workspace "$region" build rain-court
```

Edit the paving or screen rhythm in the layout and rebuild. The returned
`exports/<root>.court` is an application preview input; keep it out of Git.
Its two local tiles share one walking lane. The dev.2 tool compiles courts,
not GeoJSON. Optional browser control requires a matching local Solo app
and explicit approval in the preview tab. No automatic upload.
See the [layout and tool contract](https://github.com/abird-ai/alaya-world/blob/main/docs/COURTS.md)
in the central tools source.

The current central metadata checker can validate this checkout when its
source is available:

```sh
bun /path/to/alaya-world/tools/check.ts .
```

This optional metadata check is separate from compilation. Do not add a
floating package or sibling dependency to the regional checkout.

The private Ālaya application remains independently runnable with its built-in
sanctuary. It will read compiled published content, not this Git repository.

## License

New scaffold code, documentation and original metadata are MIT licensed.
The [Promontory](districts/promontory/osm.geojson) and
[Toa Payoh Apex](districts/toa-payoh-apex/osm.geojson) layers are
© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright),
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), not MIT.
See [sources and rights](districts/GEOGRAPHY.md#sources-and-rights)
for provenance, distribution obligations and the separately attributed
HDB comparison. Candidate URLs are not redistribution grants.
