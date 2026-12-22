# EKG Catalog

The [EKG Catalog](https://ekgf.org/catalog/) aims to share
reusable components for enterprise knowledge graphs, including use cases,
data products, datasets, ontologies, and taxonomies. The current use case
tree illustrates what the Catalog aims to share.

## Build the documentation

Install [GraphArch](https://github.com/EKGF/grapharch), then run
`make docs-build`. The site and PDF are in `output/grapharch/catalog/`.

The GraphArch project configuration is in `.grapharch/project.ttl`. The
use cases are described in RDF, one Turtle file per use case in
`docs/use-case/`.

## Describe a use case

A use case is a Turtle file and a Markdown file with the same name in the
same directory, such as `sanctions.ttl` and `sanctions.md`. A use case
with a directory of its own calls them `index.ttl` and `index.md`.

- The Turtle file gives its label, description, slug, stereotype and
  place in the tree, in the terms of the
  [EKGF use case ontology](https://ekgf.org/ekg-ontologies/). `partOf`
  names its one parent, and `usedIn` the use cases elsewhere in the tree
  that use it.
- The Markdown file holds the text of its page.
- Its IRI is `https://ekgf.org/catalog/id/use-case/` followed by its
  slug, which is unique in the Catalog. The IRI stays the same when the
  use case moves in the tree.

Its page is at `https://ekgf.org/catalog/uc/<stereotype>/<slug>/`.
