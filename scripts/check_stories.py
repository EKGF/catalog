"""Check who and what every story is for, and run its query.

A story has a label, a persona, and an outcome of its use case or of a
use case above that one: its sentence follows from these.

A scenario passes when the query returns exactly the rows it states: no
row is missing, and none is extra. The order of the rows is not checked.
"""

import re
import sys
from pathlib import Path

from rdflib import Graph, Namespace, RDF
from rdflib.namespace import DCAT, RDFS

USE_CASE = Namespace("https://ekgf.org/ontology/use-case#")
OUTCOME = Namespace("https://ekgf.org/ontology/outcome#")
STORY = Namespace("https://ekgf.org/ontology/story#")
SPARQL = Namespace("https://ekgf.org/ontology/story-impl-sparql#")
SBE = Namespace("https://ekgf.org/ontology/specification-by-example#")
DATA_ELEMENT = Namespace("https://ekgf.org/ontology/data-element#")

ROOT = Path(__file__).resolve().parent.parent / "docs" / "use-case"


class Catalog:
    """The Turtle files of the use cases, and which file says what."""

    def __init__(self, root):
        self.facts = Graph()
        self.data = {}
        self.queries = {}
        for path in sorted(root.rglob("*.ttl")):
            graph = Graph().parse(path)
            for dataset in graph.subjects(RDF.type, DCAT.Dataset):
                self.data[dataset] = graph
            for implementation, name in graph.subject_objects(SPARQL.fileName):
                self.queries[implementation] = path.parent / str(name)
            for triple in graph:
                self.facts.add(triple)

    def variable(self, element):
        """The name of the query variable that stands for a data element."""
        for manifestation in self.facts.objects(element, DATA_ELEMENT.manifestation):
            kinds = self.facts.objects(manifestation, RDF.type)
            if DATA_ELEMENT.SPARQLVariableManifestation in kinds:
                return str(self.facts.value(manifestation, DATA_ELEMENT.manifestationValue))
        raise ValueError(f"{element} names no query variable")

    def outcomes(self, story):
        """The outcomes of the use case of a story and of all above it."""
        seen, above = set(), list(self.facts.objects(story, STORY.partOfUseCase))
        while above:
            case = above.pop()
            if case not in seen:
                seen.add(case)
                above.extend(self.facts.objects(case, USE_CASE.partOf))
        return {
            outcome for case in seen for outcome in self.facts.objects(case, OUTCOME.hasOutcome)
        }

    def missing(self, story):
        """What the sentence of a story lacks, in words."""
        if self.facts.value(story, RDFS.label) is None:
            yield "it has no label"
        personas = list(self.facts.objects(story, STORY.playedBy))
        if not personas:
            yield "it names no persona"
        for persona in personas:
            if self.facts.value(persona, RDFS.label) is None:
                yield f"its persona {persona} has no label"
        outcomes = set(self.facts.objects(story, STORY.contributesTo))
        for contribution in self.facts.objects(story, STORY.outcomeContribution):
            targets = list(self.facts.objects(contribution, OUTCOME.targetOutcome))
            if len(targets) != 1:
                yield f"a contribution names {len(targets)} outcomes instead of one"
            outcomes.update(targets)
            yield from self.unclear(contribution)
        if not outcomes:
            yield "it names no outcome"
        for outcome in sorted(outcomes):
            if outcome not in self.outcomes(story):
                yield f"neither its use case nor one above it has the outcome {outcome}"

    def unclear(self, contribution):
        """What is wrong with the words that follow "so that"."""
        phrases = list(self.facts.objects(contribution, OUTCOME.soThat))
        languages = [phrase.language for phrase in phrases]
        if len(set(languages)) < len(languages):
            yield "a contribution has several phrases in one language"
        for phrase in phrases:
            words = " ".join(phrase.split())
            if not words:
                yield "a contribution has an empty phrase"
            elif words.lower().startswith("so that") or words.endswith("."):
                yield f'"{words}" has a "so that" or a full stop, which the page adds'

    def values(self, state):
        """The values a request or a result states, by query variable."""
        return {
            self.variable(self.facts.value(value, DATA_ELEMENT.dataElement)):
                self.facts.value(value, SBE.value)
            for value in self.facts.objects(state, SBE.dataElementValue)
        }

    def run(self, query, scenario):
        """The rows the query returns, and the rows the scenario states."""
        given = Graph()
        for state in self.facts.objects(scenario, SBE.given):
            for dataset in self.facts.objects(state, SBE.dataset):
                for triple in self.data[dataset]:
                    given.add(triple)
        request = self.values(self.facts.value(scenario, SBE.when))
        rows = given.query(bound(query, request)).bindings
        found = [{str(name): term.toPython() for name, term in row.items()} for row in rows]
        expected = [
            {name: term.toPython() for name, term in self.values(state).items()}
            for state in self.facts.objects(scenario, SBE.then)
        ]
        return found, expected


def bound(query, request):
    """The query with the values of the request bound to its inputs."""
    if not request:
        return query
    names = " ".join(f"?{name}" for name in request)
    terms = " ".join(term.n3() for term in request.values())
    values = f"VALUES ({names}) {{ ({terms}) }}"
    bound_query, count = re.subn(r"(?m)^WHERE \{", lambda _: f"WHERE {{ {values}", query, count=1)
    if count != 1:
        raise ValueError("the query has no line that starts with WHERE {")
    return bound_query


def same(found, expected):
    """Whether both have the same rows, each as often, in any order."""
    rest = list(expected)
    for row in found:
        if row not in rest:
            return False
        rest.remove(row)
    return not rest


def main():
    catalog = Catalog(ROOT)
    facts = catalog.facts
    scenarios = failures = 0
    for story in sorted(facts.subjects(RDF.type, STORY.Story)):
        title = facts.value(story, RDFS.label) or story
        for problem in catalog.missing(story):
            print(f"FAILED {title}: {problem}")
            failures += 1
        queries = [
            catalog.queries[implementation]
            for implementation in facts.objects(story, STORY.implementedBy)
            if implementation in catalog.queries
        ]
        tests = list(facts.objects(story, SBE.hasScenario))
        if not queries or not tests:
            print(f"FAILED {title}: it needs a query and a scenario")
            failures += 1
        for path in queries:
            query = path.read_text(encoding="utf-8")
            for scenario in tests:
                scenarios += 1
                found, expected = catalog.run(query, scenario)
                if not expected or not same(found, expected):
                    failures += 1
                    print(f"FAILED {title}: {facts.value(scenario, RDFS.label)}")
                    print(f"  expected {expected}\n  found    {found}")
    print(f"{scenarios} scenarios, {failures} failures")
    return 1 if failures or not scenarios else 0


if __name__ == "__main__":
    sys.exit(main())
