"""Three states of a shared test helper on the canon text (register D61, first trial with real models).

A helper is a test file that holds no test: other test files read it. The states ask what a review of the
item may read, what a change of the helper ends, and whether the family rule sees who wrote it.

    python3 -B v04/archive/2026-12-27-shared-test-helper-states.py v04
"""
import importlib.util
import pathlib
import sys

HARNESS = pathlib.Path(__file__).with_name("2026-12-25-d54-fixtures.py")
spec = importlib.util.spec_from_file_location("fixtures", HARNESS)
fx = importlib.util.module_from_spec(spec)
sys.modules["fixtures"] = fx
spec.loader.exec_module(fx)
ITEM = "USM-003"


def world(source, own):
    "The harness's two stories, undelivered. `own`: the helper belongs to a component that nothing depends on."
    e = fx.project(source)
    fx._two_stories(e, one=False)
    if own:
        e.add("SYS-005", "component", ["SYS-001", "PRD-001"], owns=["src/kit"], depends_on=[])
    return e, "src/kit/tests/helpers.rs" if own else "src/b/tests/helpers.rs"


def show(e, label):
    ns = e.ns
    x = ns["current"](ITEM)
    print(f"  {label}: review stands {bool(ns['latest_review'](x))}, evidence {fx._evidence(e, ITEM)}, "
          f"status {ns['status'](x, ns['findings_about'](x))}")


def changed_helper(source, own):
    e, helper = world(source, own)
    e.submit({fx._LIB: "one", helper: "h1"}, tests=fx._T_ONE)
    fx._review_all(e)
    print("  a review of the criterion may read", sorted(p[0] for p in e.ns["context"](e.ns["current"](ITEM)).code))
    show(e, "before")
    try:
        e.submit({helper: "h2"}, rerun=[])
        print("  the helper changes and no test runs again: accepted")
    except AssertionError:
        print("  the helper changes and no test runs again: refused,", fx._refused(e))
        e.submit({helper: "h2"})
        print("  the helper changes and the test runs again: accepted")
    show(e, "after")


def helper_by_the_family_of_the_code(source):
    e, helper = world(source, False)
    row = e.ns["artifact"]
    code, tester = ("astra", "gpt"), ("opus", "claude")
    test_file = "t" + e.ns["hash_json"](fx._T_ONE[fx._ONE])[:7]
    e.submit({fx._LIB: "one", helper: "h1"}, tests=fx._T_ONE, artifacts=[
        row(fx._LIB, "one", "code", *code), row(helper, "h1", "test", *code), row(fx._ONE, test_file, "test", *tester)])
    print("  accepted, evidence", fx._evidence(e, ITEM))


if __name__ == "__main__":
    text = (pathlib.Path(sys.argv[1]) / "vibeloom-implementation.md").read_text(encoding="utf-8")
    print("1. The helper belongs to the component under test")
    changed_helper(text, False)
    print("2. The helper belongs to a component that nothing depends on")
    changed_helper(text, True)
    print("3. The helper is written by the family that wrote the code")
    helper_by_the_family_of_the_code(text)
