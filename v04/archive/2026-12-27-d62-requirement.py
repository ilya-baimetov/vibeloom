"""Canon D62: the governed unit is called a requirement, throughout the canon.

It writes the three canon files and the harness of D62 from the files of 57d3363 (the harness is unchanged
since). The canon calls the unit "item" up to there. The change is one of words: `rename` puts one name for
another, no name of the engine's pseudo-code was `requirement` or `requirements` before (`main` asks), and so
the engine decides everything as it did. PAIRS holds the sentences that the new word would leave ambiguous
or false, each a text after `rename` and what stands in its place.

    python3 -B v04/archive/2026-12-27-d62-requirement.py {v04 of 57d3363} {out}
"""
import pathlib
import re
import sys

CODAE, METHODOLOGY, IMPLEMENTATION = "codæ.md", "vibeloom-methodology.md", "vibeloom-implementation.md"
HARNESS = "archive/2026-12-25-d54-fixtures.py"

PAIRS = {
    CODAE: [
        # Ilya's own edit in the review document, 2026-12-26
        ("codæ is the discipline of building and maintaining software through coding agents governed by a contract.",
         "codæ (**c**ontract-**d**riven **a**gentic **e**ngineering) is the discipline of using coding agents governed "
         "by a contract to build and maintain software."),
        # the word is wider here than a statement of behaviour
        ("One typed statement with a permanent ID that carries one obligation. |",
         "One typed statement with a permanent ID that carries one obligation. Goals, definitions and screens "
         "are requirements as much as behaviours are, each of its own type. |"),
    ],
    METHODOLOGY: [
        # the word meets the names of kinds, layers and tiers: one rule for reading them
        ("text, parents, provenance and permitted attributes. |",
         "text, parents, provenance and permitted attributes. After the name of a layer or a tier the word means any "
         "requirement there: a product requirement is any requirement of the product tier, and a system-design "
         "requirement any requirement of the system design. A kind goes by its full name in M3, as a system "
         "requirement does. |"),
        # the three kinds that this row grouped are those of the product tier whose form is EARS
        ("| Product requirement | A functional requirement, a non-functional requirement or a product constraint. |\n", ""),
        ("| A part of the domain with one consistent model | structured | ≥1 product requirement |",
         "| A part of the domain with one consistent model | structured | ≥1 EARS requirement of the product tier |"),
        ("exactly 1 aggregate, may add product requirements |",
         "exactly 1 aggregate, may add EARS requirements of the product tier |"),
        ("that it interacts with | structured | ≥1 product requirement |",
         "that it interacts with | structured | ≥1 EARS requirement of the product tier |"),
        ("| ≥1 product requirement, container or component, may add",
         "| ≥1 EARS requirement of the product tier, container or component, may add"),
    ],
    IMPLEMENTATION: [
        ("| A requirement task or `handoff`, target tier,", "| A task that writes requirements or `handoff`, target tier,"),
        ("Macro-produced public requirements make extraction incomplete",
         "Public signatures that a macro produces make extraction incomplete"),
        # the two shapes whose first line grew
        ("requirement(id, aliases[], kind, title?, text, derives_from[], provenance[]?, container_layer?, owns[]?,\n"
         "     depends_on[]?, constraint_type?, words[]?, departs_from{}?, separates[]?, untestable_reason?, "
         "unrealized_reason?, removed?)\n",
         "requirement(id, aliases[], kind, title?, text, derives_from[], provenance[]?, container_layer?, owns[]?,\n"
         "            depends_on[]?, constraint_type?, words[]?, departs_from{}?, separates[]?,\n"
         "            untestable_reason?, unrealized_reason?, removed?)\n"),
        ("requirement_state(id, revision, digest, lifecycle, base?, origin, sources?: snapshot,\n"
         "           status, rounds=0, round_start?, author?: model_ref(model,family), approved_by?,\n"
         "           imported?:",
         "requirement_state(id, revision, digest, lifecycle, base?, origin, sources?: snapshot,\n"
         "                  status, rounds=0, round_start?, author?: model_ref(model,family), approved_by?,\n"
         "                  imported?:"),
    ],
}


def rename(text):
    "Every `item` of a canon text, in its prose, its shapes and its pseudo-code. The method of a map keeps its name."
    text = re.sub(r"\b([Aa])n (`?)(?=item(?:s|_rev|_state)?\b)", r"\1 \2", text)
    return re.sub(r"(?<![A-Za-z_])([Ii])tem(?=(?:s|_rev|_state)?\b)(?!s\()",
                  lambda m: ("R" if m[1] == "I" else "r") + "equirement", text)


def code(text):
    "What the fences of a canon text hold."
    return "".join(re.split(r"(?m)^```\w*$", text)[1::2])


def harness(text):
    """The harness runs on the new names of the shapes and their fields. The names of its cases, its own helpers and
    its comments keep the old word: there `a requirement` is one of the three kinds of the product tier."""
    text = re.sub(r"\bitem(?=_rev\b|_state\b)", "requirement", text)
    text = re.sub(r"\.items\b(?!\()", ".requirements", text)
    text = re.sub(r"\bu\.item\b", "u.requirement", text)
    text = text.replace('ns["item"]', 'ns["requirement"]').replace('ns["history"]("items")', 'ns["history"]("requirements")')
    text = re.sub(r'(subject(?:"\])?\(|u\.type in \(|u\.type == )"item"', r'\1"requirement"', text)
    text = re.sub(r"(revision_basis\(i,ids_of\(|revision_basis\(|,ids_of\(|- ids_of\()items(?=[\[)])", r"\1requirements", text)
    for old, new in (
            ("fewer = _but(s.basis, items=[", "fewer = _but(s.basis, requirements=["),
            ("'items = [renamed(i,names) for i in z.requirements]', 'items = [renamed(",
             "'requirements = [renamed(i,names) for i in z.requirements]', 'requirements = [renamed(")):
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text


def main(source, out):
    source, out = pathlib.Path(source), pathlib.Path(out)
    for name, pairs in PAIRS.items():
        old = (source / name).read_text(encoding="utf-8")
        assert not re.search(r"\brequirements?\b", code(old)), "a name of the engine is taken"
        text = rename(old)
        for a, b in pairs:
            assert text.count(a) == 1, (name, text.count(a), a)
            text = text.replace(a, b)
        (out / name).write_text(text, encoding="utf-8")
    (out / "fixtures.py").write_text(harness((source / HARNESS).read_text(encoding="utf-8")), encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:3])
