# D58. A failure rests on its item and what was run

2026-12-25, by Claude in the ideation thread. Both defects were found by the checks thread while it swept the story-delivery trial. Each was rebuilt here on the canon of 79c3870 before any change. Ilya has not read this. His standing words, 2026-12-19: "if you need to change the canon - do it now".

## 1. Answer

Two defects in the canon as it stood. Both are repaired.

1. **A failed test on accepted code could be forgotten.** A failure followed the whole basis of the submission that showed it. A reworded requirement elsewhere in that basis ended the failure, and an older pass of the same test then made the item `ok` again, with the test never run again. A failure now rests on its item and what was run, and on nothing else.
2. **A criterion removed after a handoff was drawn crashed the check** of work under that handoff. The check now answers `refresh`. One clause.

## 2. The states

Each state was built on both texts. The cases are in `2026-12-25-d54-fixtures.py`.

| State | 79c3870 | D58 | Case |
|---|---|---|---|
| A rerun on unchanged code fails `t1`. Another requirement in the basis of that rerun is reworded | failure gone, the old pass of `t1` stands, the item is as it was before the failure | failure stays, `drift` | `case_a_failed_test_outlives_what_it_did_not_run` |
| The same with a failed runner: lint fails, an unrelated capability in the handoff's slice changes | failure gone, component `ok`, lint never run again | failure stays, `drift` | `case_expired_runner_failure_is_recomputed`, restated |
| A handoff is drawn, one of its criteria is removed, the work is submitted | `KeyError` | refused, `refresh` | `case_a_removed_criterion_leaves_the_handoff_to_be_drawn_again` |
| `src/a` depends on `src/b`. A test on `src/a` fails, `src/b` is repaired | failure gone | failure gone | `case_a_failed_test_ends_with_the_code_it_rests_on` |

The second row matters most. The old case stated the defect as the wanted behaviour: it expected the component to be `ok` after the unrelated capability changed. It is restated.

The fourth row is where my first form of the repair was wrong. It let a failure end only with the test file and the paths the test names, so a failure caused by a dependency stayed for good, and no code request could clear it. The checks thread built that state (`failure_in_a_dependency` in `2026-12-25-d57-story-delivery-repairs.py`). The form below is the one it proposed, restated.

## 3. The rule

A pass and a failure err in opposite directions, so they cannot share a basis. A pass that rests on more than is relevant ends too often, and the price is a rerun. A failure that rests on more than is relevant is forgotten too easily, and the price is a status that says `ok` over a failing test.

| | A pass | A failure |
|---|---|---|
| Rests on | The whole basis of its submission: its items, the decision records about them, their code | Its item's meaning and what was run |
| What was run | | A test: its own file, the paths it names and the code owned within the basis of their owners. A runner: the code under it that the basis of the failed submission owns |
| Counts when | Its submission is accepted | Its submission changed none of what was run, so the outcome speaks of accepted code |
| Ends when | Anything in the basis differs beyond an editorial revision | The item changes meaning, or accepted work changes what was run |

**Why the end of a failure is sound.** Every path a test runs lies in the code of every accepted submission that listed it, since I7 `impact` puts the owners of the exercised paths among the roots of the basis. So accepted work that ends a failure ends the earlier passes of that test with it, and the item is left without evidence until the test is run again. No pass from before a failure outlives it.

**What is new besides the end.** A failing outcome used to count only where its submission changed no code at all. It now counts where the submission changed none of what that test or runner ran. A refused delivery that fails a test on code it did not touch now marks that test's item `drift`, where before it marked nothing.

## 4. Text

Methodology:

- M2, after the table of evidence inputs: "A confirmed failure rests on less: its item and what was run. A test runs its own file, the code it exercises and the code within the basis of the components that own that code. A runner runs the code under it that the basis of the failed submission owns. A failing outcome counts against accepted code where its submission changed none of this. It stays decisive until the item changes meaning or accepted work changes any of it."
- M2, the row on decision records loses "A change to decision records alone leaves a confirmed failure decisive", which the paragraph now covers.
- M5, Conflict with code: "A confirmed failure on accepted code remains decisive until its item changes meaning or accepted work changes what was run (M2)."

Implementation, I7:

```pseudo
        need |= set(h.criteria) & g.keys()                      # in scope

def applicable(s,g,a):
    if not s.basis or not ids_of(s.basis.items) <= g.keys(): return False
    return same(s.basis,capture(ids_of(s.basis.items),g,a))

def reaches(paths,t,g):
    hit = {c.id for p in paths for c in owners(p,g)}
    return bool(paths.intersection([t.artifact] + t.exercises)
                or hit & basis({c.id for p in t.exercises for c in owners(p,g)},g))

def touches(paths,s,k,g):
    if len(k) == 2:
        return any(reaches(paths,t,g) for t in s.tests if t.id == k[1])
    return any(covers(r,[p]) and ids_of(owners(p,g)) & ids_of(s.basis.items)
               for r in config.runners if r.id == k[2] for p in paths)

def failures(x):
    g,a,failed = live_graph(x),code_snapshot([],[],[],[]),[]
    for s in work().values():
        if not s.basis: continue
        b = overlay(a,s)
        paths = changed(a,b)
        if s.verdict == "accept":
            failed = [(p,k) for p,k in failed if not touches(paths,p,k,g)]
            a = b
            continue
        c = next(c for c in lines() if c.id == s.change_id)
        seen = [(c.id,r.test_id) for r in s.valid_runs if r.outcome == "fail" and any(
                    t.id == r.test_id and x.id in tags(t,"ears") for t in s.tests)]
        if x.id in ids_of(s.basis.items):
            seen += [(c.id,"runner",f.subjects[-1].ref) for f in c.checks[0].findings
                     if f.detail == "runner failed" and any(
                         r.id == f.subjects[-1].ref and covers(r,revision_view(x).owns) for r in config.runners)]
        if any(equivalent(i,ref(x)) for i in c.checks[0].inputs if i.id == x.id):
            failed += [(s,k) for k in seen if not touches(paths,s,k,g)]
    return [k for p,k in failed if not fulfilled(x,"code",k)]
```

The item's revision at the time of the failed run is read from the inputs of that check, which hold every live item, and no longer from the basis of the submission. Under the canon the two agree. Under the story-delivery trial a delivery runs tests of items outside its basis, and only the inputs know them.

`reaches` is the relation the story-delivery trial already uses to say which accepted tests a delivery must keep. With D58 the canon and the trial share it.

## 5. Limits

| Limit | Direction | Since |
|---|---|---|
| A failure seen once stays until what was run changes. A flaky test, or a runner that fails for a reason outside the code, keeps its item in `drift` until someone changes the code or the test, or a human overrules. A passing rerun on unchanged code does not clear it | Safe: too much `drift` | Before D58 |
| A runner's failure outlives a later passing run of the same runner that another component's change set off. The end is tied to the basis of the failed submission so that the pass which ends a failure is the pass that revisits the items it marked | Safe | D58 |
| What a test runs is read from the declared dependencies. An undeclared dependency can pin on accepted code a failure that a refused submission caused | Safe | D58 |

## 6. Runs

- 386 of 386 cases: the 382, with E5 restated, and four new. `python3 v04/archive/2026-12-25-d54-fixtures.py v04/vibeloom-implementation.md`.
- Nine new named edits and the one that went stale, pointed at the new text. Each was applied alone and is caught by a case named for it.

| Named edit | Caught by |
|---|---|
| A removed criterion is still asked of the work | `case_a_removed_criterion_leaves_the_handoff_to_be_drawn_again` |
| A failure follows the whole basis again (V12: a decision record clears it) | `case_failure`, `case_a_failed_test_outlives_what_it_did_not_run` |
| A failed run counts whatever its submission changed | `case_a_failed_test_ends_with_its_item` |
| A failure outlives a change of its own item | `case_a_failed_test_ends_with_its_item` |
| A failure ends with any accepted change of code | `case_a_failed_test_outlives_what_it_did_not_run` |
| A failure outlives a change of what was run | `case_expired_runner_failure_is_recomputed` and two more |
| A failed test rests on the paths it names alone | `case_a_failed_test_ends_with_the_code_it_rests_on` |
| A failed test does not rest on its own file | `case_a_failed_test_ends_with_the_code_it_rests_on` |
| A runner failure outlives a change of the code under it | `case_expired_runner_failure_is_recomputed` |

- The checks thread's states (`2026-12-25-d57-story-delivery-repairs.py states`): the seven asked of the canon behave on this text. The other two are asked of the trial alone.
- Not run on this text: the full set of 339 named edits, the token and node sweeps. Asked of the checks thread.
- Not pinned by a case: the clause that ties the end of a runner's failure to the basis of the failed submission. It needs a project with two components under one runner.
