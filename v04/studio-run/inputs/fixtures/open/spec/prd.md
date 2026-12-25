## PRD-001 — Record a loan

```yaml
kind: functional_requirement
derives_from: [INT-002]
```

Loans should be recorded with the day they are due.

## PRD-002 — Close a loan

```yaml
kind: functional_requirement
derives_from: [INT-003]
```

When a member returns a book, the system shall close the loan.

## PRD-003 — Refuse a fourth loan

```yaml
kind: product_constraint
derives_from: [INT-004]
```

If a member has three open loans, then the system shall refuse a further one.

## PRD-004 — Show a late return

```yaml
kind: functional_requirement
derives_from: [INT-003]
```

When a member returns a book after the day it is due, the system shall show how many days late it is.
