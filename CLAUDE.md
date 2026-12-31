# EKG Catalog

Build the website and companion PDF with `make docs-build`. The
GraphArch configuration is in `.grapharch/grapharch.ttl` and source
documents are under `docs/`. Each use case is a Turtle file with a
Markdown file of the same name beside it; the [README](README.md) says
how to describe one, with its outcomes and stories. After a change to
a story, its query or the sample data, run `make check-stories`.
After a change to the general personas, the needs, a claim or
`docs/contribute/index.md`, run `make check-claims`. See
[CONTRIBUTING.md](.github/CONTRIBUTING.md) for contribution guidance.
