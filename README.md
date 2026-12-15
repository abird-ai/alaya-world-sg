# Ālaya World — Singapore

Community-authored world source for Singapore, part of
[Ālaya World](https://github.com/abird-ai/alaya-world).

**Status: planned geography.** [Rain Court](districts/rain-court/court.json)
is an original fictional layout for testing the authoring tools, not a
Singapore reconstruction. No geographic imports, published coverage or
automatic arrivals.

## Contents

- [region.json](region.json): logical source identity and development owner.
- [sources.json](sources.json): research candidates; none imported or approved.
- [PLAN.md](PLAN.md): ordered regional work and qualification.
- [library/](library/README.md): reusable model-source conventions.
- [districts/](districts/README.md): place and layout conventions.
- [CONTRIBUTING.md](CONTRIBUTING.md): contribution and rights boundaries.

## Development

With the local development tool `@alaya/world` 0.1.0-dev.1 and Bun 1.4.5,
set `tool` to the trusted standalone `alaya-world.js` and `region` to this
checkout's absolute path. No package has been published.

```sh
bun --no-install --no-env-file "$tool" --workspace "$region" inspect rain-court
bun --no-install --no-env-file "$tool" --workspace "$region" build rain-court
```

Edit the paving or screen rhythm in the layout and rebuild. The returned
`exports/<root>.court` is an application preview input; keep it out of Git.
Its two local tiles share one walking lane. There is no hosted upload or
browser-control command. See the [layout and tool contract](https://github.com/abird-ai/alaya-world/blob/main/docs/COURTS.md)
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
Imported geography, models, photographs and recordings require their own
explicit rights and attribution. This seed imports none. Candidate URLs in
sources.json are research references, not redistribution grants.
