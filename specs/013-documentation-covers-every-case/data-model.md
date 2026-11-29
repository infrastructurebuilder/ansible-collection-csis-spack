# Data model: the inventory, and the review list

**Spec**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

The collection gains no data. This spec keeps two lists of its own: the
inventory that FR-001 asks for, and the review list that FR-003 asks for.

## The inventory (`inventory.md`)

One table per kind of case, in the order of FR-001. Each row is one case:

| Field | What it holds |
| --- | --- |
| Case | the option, return value, variable, step kind, failure, behaviour, version difference or kind of site |
| Kind | interface, behaviour or site (FR-001's three kinds) |
| Where documented | the document and section a site reads first for it (FR-002), as a link; or **internal**, with why it is not documented as behaviour (the spec's first edge case) |
| Held by | the test that fails if the case loses its documentation (FR-003), or **review** for prose a test cannot judge |
| State | **documented**, or **gap** until it is closed |

Its tables:

1. Options, per module.
2. Return values, per module.
3. Role variables.
4. Step kinds.
5. Failures and refusals, per module, the shared Spack runner, the filter
   and the role.
6. Check mode and repeat runs, per module.
7. Differences by Spack version (`BEHAVIOUR`, and the scope directory on
   1.1).
8. Kinds of site, with their example.
9. Including the role: under `--tags`, and with `apply: become`.

The inventory is **complete** when no row's state is **gap** (SC-001).

## The review list (`checklists/documentation-review.md`)

What tests cannot judge (FR-003), one checkbox per item, gone through before
the spec is called done and again at each release:

- each failure says what to do;
- each option that makes a repeat run do work says so (principle II);
- each example says what kind of site it is for;
- each version difference is said where a site meets it;
- the README and the role's README do not contradict a module's
  `ansible-doc`.

An item is ticked with the date it was gone through. A release ticks them
again, under a heading for that release.
