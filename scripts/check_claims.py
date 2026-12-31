"""Check that another organization can add a child to each of the five trees.

The catalog supplies the shared tops: the use case tree, the general personas
and the list of needs. The themes and the stereotypes of the EKGF ontologies
are the tops of the other trees. `tests/fixtures/acme` plays a second
organization. Each of its claims names a top by its identifier, passes the
shapes of the ontologies together with the data of the catalog, and adds a
child to its tree when a viewer accepts it. One wrong claim is refused.

The ontologies come from a checkout of EKGF/ekg-ontologies named by the
environment variable EKG_ONTOLOGIES, or else from GitHub.
"""

import os
import re
import sys
import urllib.request
from pathlib import Path

from pyshacl import validate
from rdflib import BNode, Graph, Namespace, RDF, URIRef
from rdflib.namespace import RDFS

EKGF = "https://ekgf.org/ontology/"
CLAIM = Namespace(EKGF + "claim#")
USE_CASE = Namespace(EKGF + "use-case#")
PERSONA = Namespace(EKGF + "persona#")
OUTCOME = Namespace(EKGF + "outcome#")
ANNOTATION = Namespace(EKGF + "annotation#")
SH = Namespace("http://www.w3.org/ns/shacl#")

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "docs" / "contribute" / "index.md"
EKGID = re.compile(r"^urn:uuid:[0-9a-f]{8}-[0-9a-f]{4}-7[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")
EKGID_IN_TEXT = re.compile(r"urn:uuid:[0-9A-Fa-f-]{36}")
# Any commit: the registry, not this check, finds the one of a real claim.
COMMIT = "0" * 40


class Ontologies:
    """The EKGF ontologies with their shapes, and the query of the claims guide."""

    SOURCE = "https://raw.githubusercontent.com/EKGF/ekg-ontologies/HEAD/"
    FILES = ("ekgf-claim.ttl", "ekgf-use-case.ttl", "ekgf-persona.ttl", "ekgf-outcome.ttl",
             "ekgf-annotation.ttl")
    GUIDE = "docs/claims.md"

    def __init__(self, checkout=None):
        self.checkout = Path(checkout) if checkout else None
        self.graph = Graph()
        for name in self.FILES:
            self.graph.parse(data=self.text(name), format="turtle")
        queries = re.findall(r"```sparql\n(.*?)```", self.text(self.GUIDE), re.DOTALL)
        self.accept, = [query for query in queries if "CONSTRUCT" in query]

    def text(self, name):
        if self.checkout:
            return (self.checkout / name).read_text(encoding="utf-8")
        with urllib.request.urlopen(self.SOURCE + name, timeout=60) as response:
            return response.read().decode("utf-8")

    def refusals(self, data):
        """What the shapes refuse in this data: the thing, the shape and the message."""
        _, report, _ = validate(data, shacl_graph=self.graph, ont_graph=self.graph,
                                inference="none", do_owl_imports=False)
        found = []
        for result in report.subjects(RDF.type, SH.ValidationResult):
            shape = report.value(result, SH.sourceShape)
            while isinstance(shape, BNode):
                shape = next(self.graph.subjects(SH.property, shape))
            found.append(Refusal(report.value(result, SH.focusNode), shape,
                                 report.value(result, SH.resultMessage)))
        return found

    def accepted(self, claims):
        """The statements that a viewer who accepts these claims has in their own tree."""
        return (claims + self.graph).query(self.accept).graph


class Refusal:
    """One thing that a shape refuses."""

    def __init__(self, focus, shape, message):
        self.focus, self.shape, self.message = focus, shape, message

    def __str__(self):
        return f"{self.shape} refuses {self.focus}: {self.message}"


class Tree:
    """One of the five trees: the class of its claims, and what its tops are."""

    def __init__(self, name, claim, link, member, file, top):
        self.name, self.claim, self.link, self.member = name, claim, link, member
        self.file, self.top = file, top

    def below(self, graph, child, parent):
        """Whether the child is below the parent in this tree."""
        query = "ASK { ?child <%s>+ ?parent }" % self.link
        return bool(graph.query(query, initBindings={"child": child, "parent": parent}).askAnswer)


class Catalog:
    """The data of the catalog: the use cases with all that belongs to them,
    the general personas, the needs, and the need claims of the catalog."""

    OWNER = URIRef("https://github.com/EKGF")

    def __init__(self, root):
        self.root = root
        self.facts = Graph()
        for path in sorted((root / "docs").rglob("*.ttl")):
            self.facts.parse(path)
        self.claims = [ClaimFile(path, "EKGF/catalog", root)
                       for path in sorted((root / "claims").glob("*.ttl"))]

    def described(self, thing, kind):
        return (thing, RDF.type, kind) in self.facts

    def top_use_cases(self):
        """The use cases that are part of no other use case."""
        return [case for case in self.facts.subjects(RDF.type, USE_CASE.UseCase)
                if self.facts.value(case, USE_CASE.partOf) is None]

    def general_personas(self):
        """The personas that no use case owns."""
        return [persona for persona in self.facts.subjects(RDF.type, PERSONA.Persona)
                if self.facts.value(persona, PERSONA.partOfUseCase) is None]

    def needs(self):
        return sorted(self.facts.subjects(RDF.type, CLAIM.Need))

    def problems(self):
        """What is wrong with the shared tops, in words."""
        general = self.general_personas()
        if not general:
            yield "the catalog has no general persona"
        for persona in general:
            yield from self.unnamed(persona, "general persona")
            if self.facts.value(persona, ANNOTATION.slug) is None:
                yield f"the general persona {persona} has no slug"
        for persona in sorted(self.facts.subjects(RDF.type, PERSONA.Persona)):
            parents = set(self.facts.objects(persona, PERSONA.isSubPersonaOf))
            if persona not in general and not parents & set(general):
                yield f"the persona {persona} is not a kind of a general persona"
        if not self.needs():
            yield "the catalog has no need"
        for need in self.needs():
            yield from self.unnamed(need, "need")
            fillers = [claim.value(CLAIM.filledBy) for claim in self.claims
                       if claim.value(CLAIM.need) == need]
            if not any(self.described(filler, USE_CASE.UseCase) for filler in fillers):
                yield f"no use case of the catalog fills the need {need}"
        for claim in self.claims:
            if claim.value(CLAIM.claimedBy) != self.OWNER:
                yield f"{claim.name} is not claimed by {self.OWNER}"

    def unnamed(self, thing, sort):
        if not EKGID.match(str(thing)):
            yield f"the {sort} {thing} has no EKGID"
        for name, predicate in (("label", RDFS.label), ("definition", RDFS.comment)):
            if self.facts.value(thing, predicate) is None:
                yield f"the {sort} {thing} has no {name}"


class ClaimFile:
    """One claim file, read as the registry reads it: by the address of the file."""

    def __init__(self, path, repository, root):
        self.path = path
        self.text = path.read_text(encoding="utf-8")
        self.name = f"{repository}: {path.relative_to(root).as_posix()}"
        relative = path.relative_to(root).as_posix()
        self.address = URIRef(
            f"https://raw.githubusercontent.com/{repository}/{COMMIT}/{relative}")
        self.graph = Graph().parse(data=self.text, format="turtle", publicID=str(self.address))

    def value(self, predicate):
        return self.graph.value(self.address, predicate)

    def kinds(self):
        return set(self.graph.objects(self.address, RDF.type))

    def problems(self):
        """A file contains one claim and nothing else."""
        if set(self.graph.subjects()) != {self.address}:
            yield "the file has more in it than one claim about this document"
        if not self.text.startswith(f"# github.com/{self.name}\n"):
            yield f"the first line does not say which file this is: # github.com/{self.name}"


class SecondOrganization:
    """A repository of another organization, with its own things and its claims."""

    def __init__(self, root, repository):
        self.root, self.repository = root, repository
        self.things = Graph().parse(root / "use-cases.ttl")
        self.claims = {path.name: ClaimFile(path, repository, root)
                       for path in sorted((root / "claims").glob("*.ttl"))}
        self.refused = [ClaimFile(path, repository, root)
                        for path in sorted((root / "refused").glob("*.ttl"))]

    def owns(self, thing):
        return (thing, None, None) in self.things


class Check:
    """Runs the checks, and counts and prints what fails."""

    def __init__(self, catalog, ontologies, organization):
        self.catalog, self.ontologies, self.organization = catalog, ontologies, organization
        self.known = catalog.facts + ontologies.graph
        # One validation of the catalog with every correct claim: the catalog is large.
        self.files = [*catalog.claims, *organization.claims.values()]
        self.together = self.refused(organization.things, *(file.graph for file in self.files))
        self.checks = self.failures = 0
        self.trees = [
            Tree("use cases", USE_CASE.PartOfClaim, USE_CASE.partOf, USE_CASE.UseCase,
                 "crm-part-of-client-360.ttl",
                 lambda top: catalog.described(top, USE_CASE.UseCase)),
            Tree("personas", PERSONA.SubPersonaClaim, PERSONA.isSubPersonaOf, PERSONA.Persona,
                 "group-cfo-is-an-executive.ttl",
                 lambda top: top in catalog.general_personas()),
            Tree("outcomes", OUTCOME.ContributionClaim, OUTCOME.contributesTo, OUTCOME.Outcome,
                 "client-retention-for-profitability.ttl",
                 lambda top: (top, OUTCOME.stereotype, OUTCOME.OutcomeStereoTypeTheme)
                 in ontologies.graph),
            Tree("use case stereotypes", USE_CASE.StereoTypeClaim, USE_CASE.subStereoTypeOf,
                 USE_CASE.UseCaseStereoType, "regulatory-report-is-a-use-case.ttl",
                 lambda top: (top, RDF.type, USE_CASE.UseCaseStereoType) in ontologies.graph),
            Tree("outcome stereotypes", OUTCOME.StereoTypeClaim, OUTCOME.subStereoTypeOf,
                 OUTCOME.OutcomeStereoType, "key-result-is-an-objective.ttl",
                 lambda top: (top, RDF.type, OUTCOME.OutcomeStereoType) in ontologies.graph),
        ]

    def expect(self, title, problems):
        """One check, which passes when it has no problems."""
        self.checks += 1
        problems = list(problems)
        if problems:
            self.failures += 1
            print(f"FAILED {title}")
            for problem in problems:
                print(f"  {problem}")
        return not problems

    def refused(self, *graphs):
        """What the shapes refuse in these graphs together with the catalog."""
        data = Graph()
        for graph in (self.catalog.facts, *graphs):
            data += graph
        return self.ontologies.refusals(data)

    def refused_with_the_catalog(self, claim):
        """What the shapes refuse about one claim, with the catalog in the data."""
        return [refusal for refusal in self.together if refusal.focus == claim.address]

    def tops(self):
        addresses = {file.address for file in self.files}
        self.expect("the shared tops of the catalog", self.catalog.problems())
        self.expect("the catalog passes the shapes of the ontologies",
                    [refusal for refusal in self.together if refusal.focus not in addresses])
        for claim in self.catalog.claims:
            self.expect(claim.name, [*claim.problems(), *self.ontologies_alone(claim),
                                     *self.refused_with_the_catalog(claim)])

    def claims(self):
        """Each claim of the second organization is correct, also on its own."""
        organization = self.organization
        for tree in self.trees:
            claim = organization.claims[tree.file]
            self.expect(f"{tree.name}: {claim.name}", self.claim_problems(tree, claim))
        need = organization.claims["crm-fills-the-need-crm.ttl"]
        self.expect(f"needs: {need.name}", self.need_problems(need))
        expected = len(self.trees) + 1
        self.expect("one claim file for each tree and one for a need",
                    [] if len(organization.claims) == expected else
                    [f"{len(organization.claims)} files instead of {expected}"])

    def claim_problems(self, tree, claim):
        child, parent = claim.value(CLAIM.child), claim.value(CLAIM.parent)
        yield from claim.problems()
        if tree.claim not in claim.kinds():
            yield f"it is not a {tree.claim}"
        if not tree.top(parent):
            yield f"its parent {parent} is not a shared top of the tree of {tree.name}"
        if not self.organization.owns(child) or (child, None, None) in self.known:
            yield f"its child {child} is not a thing of the second organization alone"
        if tree.below(self.known + self.organization.things, child, parent):
            yield "the child is below the parent without the claim"
        yield from self.ontologies_alone(claim)
        yield from self.refused_with_the_catalog(claim)

    def need_problems(self, claim):
        yield from claim.problems()
        if CLAIM.NeedClaim not in claim.kinds():
            yield "it is not a need claim"
        if claim.value(CLAIM.need) not in self.catalog.needs():
            yield f"its need {claim.value(CLAIM.need)} is not on the list of the catalog"
        if not self.organization.owns(claim.value(CLAIM.filledBy)):
            yield "the use case that fills the need is not one of the second organization"
        alternatives = [own for own in self.catalog.claims
                        if own.value(CLAIM.need) == claim.value(CLAIM.need)]
        if not alternatives:
            yield "no use case of the catalog fills the same need, so it has no alternative"
        yield from self.ontologies_alone(claim)
        yield from self.refused_with_the_catalog(claim)

    def ontologies_alone(self, claim):
        """The file passes before anybody knows what it is about."""
        for refusal in self.ontologies.refusals(claim.graph):
            yield f"on its own, {refusal}"

    def wrong(self):
        """A persona under an outcome is refused, by the shape of that tree."""
        for claim in self.organization.refused:
            shapes = {refusal.shape
                      for refusal in self.refused(claim.graph, self.organization.things)}
            self.expect(f"refused: {claim.name}",
                        [] if shapes == {OUTCOME.ContributionClaimShape} else
                        [f"refused by {sorted(shapes) or 'no shape'} instead of by "
                         f"{OUTCOME.ContributionClaimShape}"])
        self.expect("a wrong claim to refuse",
                    [] if self.organization.refused else ["there is none"])

    def accept(self):
        """A viewer who accepts the claims has the child in each of the five trees."""
        organization = self.organization
        claims = Graph()
        for tree in self.trees:
            claims += organization.claims[tree.file].graph
        added = self.ontologies.accepted(claims)
        expected = {
            (claim.value(CLAIM.child), tree.link, claim.value(CLAIM.parent))
            for tree in self.trees for claim in [organization.claims[tree.file]]
        }
        self.expect("accepting the claims adds one statement for each tree",
                    [] if set(added) == expected else
                    [f"{len(added)} statements: {sorted(added)}"])
        viewer = self.catalog.facts + organization.things + added
        for tree in self.trees:
            claim = organization.claims[tree.file]
            child, parent = claim.value(CLAIM.child), claim.value(CLAIM.parent)
            self.expect(f"{tree.name}: the child is in the tree of the viewer",
                        [] if tree.below(viewer + self.ontologies.graph, child, parent) else
                        [f"{child} is not below {parent}"])
        self.expect("the tree of the viewer passes the shapes of the ontologies",
                    self.refused(organization.things, added))

    def guide(self):
        """The examples and identifiers on the page for contributors are real."""
        text = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"```turtle\n(.*?)```", text, re.DOTALL)
        files = [self.organization.root / "use-cases.ttl",
                 *(claim.path for claim in self.organization.claims.values())]
        self.expect("the page for contributors has every file of the second organization",
                    [f"{path.name} is not on the page as it is in the fixture"
                     for path in files if path.read_text(encoding="utf-8") not in blocks])
        tops = [*self.catalog.top_use_cases(), *self.catalog.general_personas(),
                *self.catalog.needs()]
        self.expect("the page for contributors names every top of the catalog",
                    [f"{top} is not on the page" for top in tops if str(top) not in text])
        known = self.known + self.organization.things
        unknown = sorted({found for found in EKGID_IN_TEXT.findall(text)
                          if (URIRef(found), RDF.type, None) not in known})
        self.expect("the page for contributors names only things that exist",
                    [f"{found} is not described" for found in unknown])

    def run(self):
        self.tops()
        self.claims()
        self.wrong()
        self.accept()
        self.guide()
        print(f"{self.checks} checks, {self.failures} failures")
        return 1 if self.failures or not self.checks else 0


def main():
    ontologies = Ontologies(os.environ.get("EKG_ONTOLOGIES"))
    organization = SecondOrganization(ROOT / "tests" / "fixtures" / "acme", "acme/use-cases")
    return Check(Catalog(ROOT), ontologies, organization).run()


if __name__ == "__main__":
    sys.exit(main())
