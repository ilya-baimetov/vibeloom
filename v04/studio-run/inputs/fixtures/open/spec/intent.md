## INT-001 — Loan

```yaml
kind: term
derives_from: []
words: [loan, loans]
```

The lending of one book to one member until the day it is due.

## INT-002 — Borrow a book

```yaml
kind: capability
derives_from: []
```

A member borrows a book and knows when it is due.

## INT-003 — Return a book

```yaml
kind: capability
derives_from: []
```

A member returns a book, and a late return is noticed.

## INT-004 — Three books

```yaml
kind: constraint
derives_from: []
constraint_type: limit
```

A member has at most three books at a time.
