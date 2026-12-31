---
title: Add to the trees
description: >-
  How another organization places its own use cases, personas,
  outcomes and stereotypes under the shared tops of the EKG Catalog,
  and says which need a use case fills.
---

# Add to the trees from your own repository

The Catalog supplies the first levels of five trees and a list of
needs. Anyone can place their own things below them. You do that with
a claim: a small file in your own repository. You do not open a pull
request here, and nobody has to approve your claim.

A claim says who claims what. It does not say that the claim is right.
Each viewer chooses which claims are in their own tree, so the Catalog
does not decide what goes below its tops.

Claims meet only when they name the same parent. That is why shared,
neutral tops matter: two organizations that both place a use case
under Client 360 can find each other.

The [claims guide][claims] of the EKGF ontologies describes every kind
of claim. This page says which parents the Catalog offers and shows
one complete claim for each tree.

## The five trees

- **Use cases.** A use case is part of one other use case. The class
  of the claim is `use-case:PartOfClaim`.
- **Personas.** A persona is a kind of one or more other personas. The
  class of the claim is `persona:SubPersonaClaim`.
- **Outcomes.** An outcome contributes to one or more other outcomes.
  The class of the claim is `outcome:ContributionClaim`.
- **Use case stereotypes.** A stereotype is a kind of one or more
  other stereotypes. The class of the claim is
  `use-case:StereoTypeClaim`.
- **Outcome stereotypes.** The same, with the class
  `outcome:StereoTypeClaim`.

A use case, persona, outcome or need is named by its [EKGID][ekgid]. A
stereotype keeps its own IRI.

## The shared tops

### Use cases

Every use case of the [use case tree](https://ekgf.org/catalog/uc/)
can be a parent. Its EKGID is the subject in its Turtle file under
[`docs/use-case/`][use-cases]. These are the use cases at the top:

- Client 360 / Customer 360:
  `urn:uuid:01a2cd98-eef7-7b27-80ae-37353258928a`
- Complex Construction Project Quotations:
  `urn:uuid:01a2cd98-eef7-7c44-9f49-fac9c0be23c8`
- Core Record Management:
  `urn:uuid:01a2cd98-eef8-70d8-8b14-c93c4d3745e6`
- Cybersecurity: `urn:uuid:01a2cd98-eef8-7bde-b532-560b7aaac3cd`
- Data Privacy & Governance:
  `urn:uuid:01a2cd98-eef8-7b8d-9d82-1e0a14312cad`
- Digital Twin of Technology and Data Landscape:
  `urn:uuid:01a2cd98-eef8-7753-a0bb-26bcfa5792ee`
- Enterprise Fraud Detection:
  `urn:uuid:01a2cd98-eef8-74c7-8fe7-c2ea51fe65fa`
- Enterprise Risk & Compliance Management:
  `urn:uuid:01a2cd98-eef8-7864-b5a5-baad297843d9`
- Enterprise-Spanning Regulatory Reports:
  `urn:uuid:01a2cd98-eef8-7a9f-90b6-5823b2824a02`
- Legal Entity Management:
  `urn:uuid:01a2cd98-eef8-7bff-9221-2069c41035d8`
- Organization Management:
  `urn:uuid:01a2cd98-eef8-722f-bab4-d2010472f3a6`
- Other Usecases: `urn:uuid:01a2cd98-eef8-7ecd-bd9e-31086e6b4a9f`
- Recommendation Engine:
  `urn:uuid:01a2cd98-eef8-762e-a0be-4b9af5cc129e`
- Supply Chain Management:
  `urn:uuid:01a2cd98-ef2d-71e6-96e5-fc48662284f0`

### Personas

The general personas are in [`docs/persona/personas.ttl`][personas].
No use case owns them, so a persona of any use case can be a kind of
one of them:

- Analyst: `urn:uuid:01a2cdb9-c06f-7fb7-ab5d-2ef9b294dbfc`
- Executive: `urn:uuid:01a2cdb9-c064-738f-af9c-34388fe4a325`
- Investigator: `urn:uuid:01a2cdb9-c073-75f4-8ee5-ae00172fd0a5`
- Manager: `urn:uuid:01a2cdb9-c068-7da3-b3b6-71b05a36bce7`
- Officer: `urn:uuid:01a2cdb9-c06c-7bf6-89cb-bcf87080d916`

The list is short on purpose. It has the general personas that the
personas of the Catalog are a kind of, and Executive. A persona that
fits none of them can still be claimed under a persona of a use case,
or stand on its own.

### Outcomes

The tops are the 14 themes of the [Outcome Ontology][outcome]. The
Catalog adds none of its own:

- Accountability: `urn:uuid:01a2cd7b-97f8-7230-9ec0-0ab2e173ade1`
- Composable Business: `urn:uuid:01a2cd7b-97f8-7574-824f-0e3689eac3ed`
- Contextual Truth: `urn:uuid:01a2cd7b-97f8-7e89-9098-18eea79ee0d2`
- Digital Assets: `urn:uuid:01a2cd7b-97f8-71d4-9339-668ed4552d04`
- Environmental Sustainability:
  `urn:uuid:01a2cd7b-97f8-78db-950a-80692cf907ef`
- Fairness: `urn:uuid:01a2cd7b-97f8-72c6-9b66-ed8e48f25d23`
- Manage Profitability:
  `urn:uuid:01a2cd7b-97f8-726a-8b7c-5170ee9b6267`
- Manage Risk & Compliance:
  `urn:uuid:01a2cd7b-97f8-77a0-b6c3-19b5c93df37d`
- Openness: `urn:uuid:01a2cd7b-97f8-7e50-b59e-2bea8761789c`
- Power of Abstraction:
  `urn:uuid:01a2cd7b-97f8-7b88-8268-74816e72e625`
- Resilience: `urn:uuid:01a2cd7b-97f8-7355-a20a-5aa169ba83a7`
- Reusability: `urn:uuid:01a2cd7b-97f8-7713-aac1-35a7f53f78fb`
- Sustainability: `urn:uuid:01a2cd7b-97f8-74d8-8d82-66d2ac10c193`
- Transparency: `urn:uuid:01a2cd7b-97f8-7c6e-ac6e-5243b1ddcf3a`

The outcomes of the use cases in the Catalog do not state yet which
theme they contribute to.

### Stereotypes

The tops are the stereotypes that the ontologies have built in. The
Catalog adds none of its own. In the claims below, `use-case:` stands
for `https://ekgf.org/ontology/use-case#` and `outcome:` for
`https://ekgf.org/ontology/outcome#`.

The nine use case stereotypes of the [Use Case Ontology][use-case]:

- Enterprise: `use-case:UseCaseStereoTypeEnterprise`
- Business Capability Area:
  `use-case:UseCaseStereoTypeBusinessCapabilityArea`
- Business Capability: `use-case:UseCaseStereoTypeBusinessCapability`
- Data Landscape: `use-case:UseCaseStereoTypeDataLandscape`
- Data Domain: `use-case:UseCaseStereoTypeDataDomain`
- Data Subdomain: `use-case:UseCaseStereoTypeDataSubdomain`
- Use Case: `use-case:UseCaseStereoTypeUseCase`
- Data Transformation: `use-case:UseCaseStereoTypeDataTransformation`
- Application: `use-case:UseCaseStereoTypeApplication`

The four outcome stereotypes of the Outcome Ontology:

- Theme: `outcome:OutcomeStereoTypeTheme`
- Goal: `outcome:OutcomeStereoTypeGoal`
- Objective: `outcome:OutcomeStereoTypeObjective`
- Benefit: `outcome:OutcomeStereoTypeBenefit`

A stereotype that is a kind of one of these has a fallback: a tool
that does not know it treats it as its parent. See [kinds of
stereotypes][kinds].

### Needs

A need is something that organizations need and several use cases can
fill. Use cases that fill the same need are alternatives for each
other. The list is in [`docs/need/needs.ttl`][needs]:

- Anti-money laundering (AML):
  `urn:uuid:01a2cdb9-c086-7999-a847-d5ce7b60cf56`
- Customer relationship management (CRM):
  `urn:uuid:01a2cdb9-c07b-7591-972b-cccf99b163fb`
- Fraud detection: `urn:uuid:01a2cdb9-c08a-75f2-8437-ef5db14f504a`
- Know your customer (KYC):
  `urn:uuid:01a2cdb9-c07e-715f-b987-67b2ca683a57`
- Sanctions screening: `urn:uuid:01a2cdb9-c082-755b-8ce7-54336106dd0b`

The Catalog says which of its own use cases fills each need in the
same way as everyone else: with the claim files in
[`claims/`][catalog-claims].

A need that is not on the list is added with a pull request to
`docs/need/needs.ttl`. That is the one thing on this page that needs a
change here, because a need is useful only when everyone names the
same one.

## Write a claim

1. Describe your own use case, persona, outcome or stereotype in your
   own repository. Give a use case, persona or outcome an EKGID.
2. Add one file for each claim, for example in a directory `claims/`.
   The file contains the one claim and nothing else. Its subject is
   `<>`, "this document", so the address of the file identifies the
   claim.
3. Name the parent by the identifier on this page, and yourself with
   `claim:claimedBy`: an IRI that identifies your organization, such
   as its address on GitHub.
4. Check the claim, as described under
   [Check your claims](#check-your-claims).

The claim counts from the moment it is on the default branch of your
repository.

## Examples

Acme is an invented organization. This is what it publishes in its own
repository, `github.com/acme/use-cases`:

```turtle
# github.com/acme/use-cases: use-cases.ttl
# What Acme, an invented second organization, publishes in its own repository.
# The claims in claims/ place these things under the shared tops of the catalog.
@prefix claim: <https://ekgf.org/ontology/claim#> .
@prefix outcome: <https://ekgf.org/ontology/outcome#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix persona: <https://ekgf.org/ontology/persona#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix use-case: <https://ekgf.org/ontology/use-case#> .

<urn:uuid:01a2cdb9-c091-703e-8b97-eeedce989da6> a use-case:UseCase ;
    rdfs:label "CRM"@en ;
    rdfs:comment "Customer relationship management, from Acme."@en ;
    use-case:hasStereoType use-case:UseCaseStereoTypeBusinessCapability .

<urn:uuid:01a2cdb9-c095-7f73-87b0-061ceee53214> a persona:Persona ;
    rdfs:label "Group CFO"@en ;
    rdfs:comment "Is responsible for the money of the whole Acme group."@en .

<urn:uuid:01a2cdb9-c099-739d-8a0f-84325d36200b> a outcome:Outcome ;
    outcome:stereotype outcome:OutcomeStereoTypeBenefit ;
    rdfs:label "Higher client retention"@en ;
    rdfs:comment "More clients stay with Acme from one year to the next."@en .

<https://acme.example/stereotype/RegulatoryReport> a owl:NamedIndividual , use-case:UseCaseStereoType ;
    rdfs:label "Regulatory Report"@en ;
    rdfs:comment "A use case that delivers a report to a regulator."@en .

<https://acme.example/stereotype/KeyResult> a owl:NamedIndividual , outcome:OutcomeStereoType ;
    rdfs:label "Key Result"@en ;
    rdfs:comment "A measurable result that shows progress towards an objective."@en .
```

### A use case

The CRM use case of Acme is part of Client 360:

```turtle
# github.com/acme/use-cases: claims/crm-part-of-client-360.ttl
@prefix claim: <https://ekgf.org/ontology/claim#> .
@prefix use-case: <https://ekgf.org/ontology/use-case#> .

<> a use-case:PartOfClaim ;
    claim:child <urn:uuid:01a2cdb9-c091-703e-8b97-eeedce989da6> ;    # CRM, from Acme
    claim:parent <urn:uuid:01a2cd98-eef7-7b27-80ae-37353258928a> ;   # Client 360 / Customer 360, from the catalog
    claim:claimedBy <https://github.com/acme> .
```

A use case has one parent, so Acme makes one such claim for a use case
at a time.

### A persona

The Group CFO of Acme is a kind of Executive:

```turtle
# github.com/acme/use-cases: claims/group-cfo-is-an-executive.ttl
@prefix claim: <https://ekgf.org/ontology/claim#> .
@prefix persona: <https://ekgf.org/ontology/persona#> .

<> a persona:SubPersonaClaim ;
    claim:child <urn:uuid:01a2cdb9-c095-7f73-87b0-061ceee53214> ;    # Group CFO, from Acme
    claim:parent <urn:uuid:01a2cdb9-c064-738f-af9c-34388fe4a325> ;   # Executive, from the catalog
    claim:claimedBy <https://github.com/acme> .
```

### An outcome

Higher client retention contributes to the theme Manage Profitability:

```turtle
# github.com/acme/use-cases: claims/client-retention-for-profitability.ttl
@prefix claim: <https://ekgf.org/ontology/claim#> .
@prefix outcome: <https://ekgf.org/ontology/outcome#> .

<> a outcome:ContributionClaim ;
    claim:child <urn:uuid:01a2cdb9-c099-739d-8a0f-84325d36200b> ;    # Higher client retention, from Acme
    claim:parent <urn:uuid:01a2cd7b-97f8-726a-8b7c-5170ee9b6267> ;   # the theme Manage Profitability
    claim:claimedBy <https://github.com/acme> .
```

### A use case stereotype

Regulatory Report is a kind of Use Case:

```turtle
# github.com/acme/use-cases: claims/regulatory-report-is-a-use-case.ttl
@prefix claim: <https://ekgf.org/ontology/claim#> .
@prefix use-case: <https://ekgf.org/ontology/use-case#> .

<> a use-case:StereoTypeClaim ;
    claim:child <https://acme.example/stereotype/RegulatoryReport> ;
    claim:parent use-case:UseCaseStereoTypeUseCase ;
    claim:claimedBy <https://github.com/acme> .
```

### An outcome stereotype

Key Result is a kind of Objective:

```turtle
# github.com/acme/use-cases: claims/key-result-is-an-objective.ttl
@prefix claim: <https://ekgf.org/ontology/claim#> .
@prefix outcome: <https://ekgf.org/ontology/outcome#> .

<> a outcome:StereoTypeClaim ;
    claim:child <https://acme.example/stereotype/KeyResult> ;
    claim:parent outcome:OutcomeStereoTypeObjective ;
    claim:claimedBy <https://github.com/acme> .
```

### A need

The CRM use case of Acme fills the need customer relationship
management. The use case Customer Relationship Management of the
Catalog fills the same need, so the two are alternatives:

```turtle
# github.com/acme/use-cases: claims/crm-fills-the-need-crm.ttl
@prefix claim: <https://ekgf.org/ontology/claim#> .

<> a claim:NeedClaim ;
    claim:need <urn:uuid:01a2cdb9-c07b-7591-972b-cccf99b163fb> ;       # the need CRM, from the catalog
    claim:filledBy <urn:uuid:01a2cdb9-c091-703e-8b97-eeedce989da6> ;   # CRM, from Acme
    claim:claimedBy <https://github.com/acme> .
```

## Check your claims

The ontologies have a shape for each kind of claim. Validate a claim
together with the ontologies, from a checkout of
[EKGF/ekg-ontologies][ontologies]:

```sh
cat ekgf-claim.ttl ekgf-use-case.ttl ekgf-persona.ttl \
    ekgf-outcome.ttl ekgf-annotation.ttl > claim-ontologies.ttl
pyshacl -s claim-ontologies.ttl -e claim-ontologies.ttl -f human \
    claims/crm-part-of-client-360.ttl
```

The shapes check more when they can also see what the claim is about.
Add your own Turtle files and those of the Catalog to the data for
that. A claim that places a persona under an outcome is then refused,
for example.

A viewer who accepts a claim has the ordinary property in their own
tree, such as `use-case:partOf` from the CRM use case of Acme to
Client 360. The claims guide has the [query that makes those
statements][tree].

This repository tests all of the above with the files of Acme, which
are in [`tests/fixtures/acme/`][fixture]:

```sh
pip install -r scripts/requirements.txt
make check-claims
```

[claims]:
  https://github.com/EKGF/ekg-ontologies/blob/main/docs/claims.md
[tree]:
  https://github.com/EKGF/ekg-ontologies/blob/main/docs/claims.md#from-claims-to-a-tree
[kinds]:
  https://github.com/EKGF/ekg-ontologies/blob/main/docs/stereotype-kinds.md
[ekgid]:
  https://github.com/EKGF/ekg-ontologies/blob/main/docs/ekgid.md
[ontologies]: https://github.com/EKGF/ekg-ontologies
[outcome]:
  https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-outcome.ttl
[use-case]:
  https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-use-case.ttl
[use-cases]: https://github.com/EKGF/catalog/tree/main/docs/use-case
[personas]:
  https://github.com/EKGF/catalog/blob/main/docs/persona/personas.ttl
[needs]: https://github.com/EKGF/catalog/blob/main/docs/need/needs.ttl
[catalog-claims]: https://github.com/EKGF/catalog/tree/main/claims
[fixture]:
  https://github.com/EKGF/catalog/tree/main/tests/fixtures/acme
