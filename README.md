# EKG Catalog

The [EKG Catalog](https://ekgf.org/catalog/) aims to share reusable
components for enterprise knowledge graphs, including use cases, data
products, datasets, ontologies, and taxonomies. The current use case
tree illustrates what the Catalog aims to share.

## Build the documentation

Install [GraphArch](https://github.com/EKGF/grapharch), then run
`make docs-build`. The site and PDF are in
`output/grapharch/catalog/`.

The GraphArch project configuration is in `.grapharch/project.ttl`.
The use cases are described in RDF, one Turtle file per use case in
`docs/use-case/`.

## Describe a use case

A use case is a Turtle file and a Markdown file with the same name in
the same directory, such as `sanctions.ttl` and `sanctions.md`. A use
case with a directory of its own calls them `index.ttl` and
`index.md`.

- The Turtle file gives its label, description, slug, stereotype and
  place in the tree, in the terms of the
  [EKGF use case ontology](https://ekgf.org/ekg-ontologies/). `partOf`
  names its one parent, and `usedIn` the use cases elsewhere in the
  tree that use it.
- The Markdown file holds the text of its page.
- Its IRI is `https://ekgf.org/catalog/id/use-case/` followed by its
  slug, which is unique in the Catalog. The IRI stays the same when
  the use case moves in the tree.

Its page is at `https://ekgf.org/catalog/uc/<stereotype>/<slug>/`.

Outcomes, stories, personas and data elements have pages of their own,
such as `/catalog/outcome/<stereotype>/<outcome>/` and
`/catalog/story/<use case>/<story>/`. The sections of every page are at
`/-/<section>/` beneath its address.

### Outcomes

The Turtle file also states the outcomes of the use case with
`outcome:hasOutcome`. They have a part of the page to themselves, so
the Markdown file does not repeat them. The IRI of an outcome is
`https://ekgf.org/catalog/id/outcome/<use case>/<outcome>`.

### Stories

[Know Your Customer](docs/use-case/client-360/know-your-customer/) is
the example of a use case that is described in full:

- `stories/` has two files per story: a Turtle file that says who the
  story is for, which outcome it contributes to, what goes in, what
  comes out and at least one scenario, and a SPARQL query in a `.rq`
  file of the same name.
- `personas.ttl` has the personas and `data-elements.ttl` the data
  elements that the stories share. Each data element names the
  variable that stands for it in the queries.
- `sample-data/` has the datasets that the scenarios are given. All of
  it is invented. Never use the name of a real person or company, or
  one from a real sanctions list.

Every query runs on the sample data of its scenarios, and has to
return exactly the rows they state:

```sh
pip install -r scripts/requirements.txt
make check-stories
```

A query starts its pattern with a line `WHERE {`, and the check binds
the inputs of the story there.
