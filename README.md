# EKG Catalog

The [EKG Catalog](https://ekgf.org/catalog/) aims to share reusable
components for enterprise knowledge graphs, including use cases, data
products, datasets, ontologies, and taxonomies. The current use case
tree illustrates what the Catalog aims to share.

## Build the documentation

Install [GraphArch](https://github.com/EKGF/grapharch), then run
`make docs-build`. The site and PDF are in
`output/grapharch/catalog/`.

The GraphArch project configuration is in `.grapharch/grapharch.ttl`.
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
- Its identifier is an [EKGID][ekgid]: a UUID URN of version 7 in
  lower case, such as
  `<urn:uuid:01942b6e-7c1a-7f3e-9b52-4d8e6a10c3f7>`. Create it once,
  for example with `uuidgen -7`, and never calculate it from a name.
  It stays the same when the use case moves in the tree or gets
  another label or slug. A comment with the label after a reference
  keeps the file readable:
  `use-case:partOf <urn:uuid:…> ; # Client 360`.
- Its slug is unique in the Catalog and gives the page its address.

Its page is at `https://ekgf.org/catalog/uc/<stereotype>/<slug>/`.

Outcomes, stories, personas and data elements have pages of their own,
such as `/catalog/outcome/<stereotype>/<outcome>/` and
`/catalog/story/<use case>/<story>/`. The sections of every page are at
`/-/<section>/` beneath its address.

### Outcomes

The Turtle file also states the outcomes of the use case with
`outcome:hasOutcome`. They have a part of the page to themselves, so
the Markdown file does not repeat them.

Outcomes, stories, personas and data elements are identified by an
EKGID as well. The implementation of a story is not: its IRI is
`https://ekgf.org/catalog/id/story/<story>/sparql`.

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

A story reads as one sentence: "As a KYC analyst, I want to see a
customer in one view, so that we spend less time on manual reviews
(Operational efficiency)." The site makes it from the persona, the
label and the outcome of the story, so do not write it yourself:

- The label starts with a verb and reads well after "I want to".
- The outcome is one of the use case of the story, or of a use case
  above that one in the tree.
- `story:outcomeContribution` names the outcome and gives the words
  after "so that" in `outcome:soThat`: what this one story brings
  about, as a part of the outcome. Leave out "so that" and the full
  stop, write what is true for every reader ("we", "customers"), and
  do not repeat the label. `story:contributesTo` names an outcome
  without such words.
- `rdfs:comment` is optional. It says in one or two sentences what the
  sentence does not, such as which records count.

The check reports a story without a persona, a label or such an
outcome. It also runs every query on the sample data of its scenarios,
and the query has to return exactly the rows they state:

```sh
pip install -r scripts/requirements.txt
make check-stories
```

A query starts its pattern with a line `WHERE {`, and the check binds
the inputs of the story there.

## Shared tops and claims

Other organizations place their own use cases, personas, outcomes and
stereotypes under the tops of the Catalog with a claim file in their
own repository, not with a pull request here.
[Add to the trees](docs/contribute/index.md) says how, and names
every top by its identifier.

- The use case tree in `docs/use-case/` is the top of the use cases.
- `docs/persona/personas.ttl` has the general personas, such as
  Executive. No use case owns them. A persona of a use case names the
  general persona that it is a kind of with `persona:isSubPersonaOf`.
- The tops of the outcomes are the themes of the Outcome Ontology,
  and the tops of the stereotypes are the stereotypes that the
  ontologies have built in. The Catalog adds none.
- `docs/need/needs.ttl` has the list of needs, such as CRM. Each file
  in `claims/` is one claim that a use case of the Catalog fills a
  need.

`tests/fixtures/acme/` plays a second organization, which is
invented. The check validates its claims with the shapes of the
[EKGF ontologies](https://github.com/EKGF/ekg-ontologies) together
with the data of the Catalog, refuses a wrong claim, and shows that
accepting the claims adds a child to each of the five trees:

```sh
pip install -r scripts/requirements.txt
make check-claims
```

It reads the ontologies from GitHub, or from a checkout that
`EKG_ONTOLOGIES` names.

[ekgid]:
  https://github.com/EKGF/ekg-ontologies/blob/main/docs/ekgid.md
