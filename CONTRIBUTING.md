# Contributing

Read [PLAN.md](PLAN.md) and the
[central contribution guide](https://github.com/abird-ai/alaya-world/blob/main/CONTRIBUTING.md).

- Preserve stable region/place identities and explicit geographic references.
- Use text layouts to compose independently editable source assets.
- Keep .blend models in Git, with relative or deliberately packed dependencies;
  review assets above 50 MiB and keep files below GitHub's 100 MiB hard limit.
- Keep builds, renders, Blender backups, credentials and private source inputs out.
- Record attribution, exact source version and rights before importing anything.
- Separate observed facts, estimates and artistic additions.
- Use your own AI account or local model; do not submit API keys or credentials.
- State what was actually checked and what remains unverified.
- Submit a PR with a clear purpose and, for artwork, before/after views when
  the preview tools are available.

A merge is source acceptance. Live publication will require a qualified
artifact and the trusted publisher's existing policy. Registering this
repository does not enable arrivals or authorize infrastructure changes.

For shared schemas/tools/assets, contribute to the central repository.
For Singapore geography, local architecture and places, contribute here.

## Promontory review

The [request workflow](.github/workflows/promontory.yml) is disabled by
default. If enabled by maintainers, a non-draft PR to main affecting the
region, Promontory layout, map or licence can request an isolated review.
Only the PR number and exact commit IDs are forwarded. No PR checkout,
scripts, upload credentials or private app source belong in this workflow.
Keep it metadata-only; a successful request is **not** a passing build.

- Continue to [build and inspect locally](README.md#development). No
  account or hosted build is required for a local edit.
- For an authorized review, check the exact proposed commit and full walk
  root in the trusted build summary. Use the matching portable Solo host
  with the private JSON download, outside its public directory. Check the
  visible root, route, source changes and rights before approving.
- Only designated reviewers other than the author qualify. Use the exact
  review body `Promontory: <full walk root>` on the reviewed head. A new
  head needs a new approval. A merged PR requests a separate rebuild, not
  a live update. Do not attach private downloads or credentials to the PR.
