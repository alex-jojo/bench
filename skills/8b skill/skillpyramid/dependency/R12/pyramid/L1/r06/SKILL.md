---
name: dependency-r12-r06
description: |
  Generate mapped_rows for reporting-line detail by reusing load-dictionary prerequisite.
---

# Dependency R12 R06: Mapped Rows Generation

## Purpose
Generate `mapped_rows` for reporting-line detail by reusing dictionary attachment prerequisite.

## When to Use
When the worksheet requires `mapped_rows` but lacks `account_index` or `dictionary_attached` in the starting stock. This skill delegates dictionary attachment to the canonical `load-dictionary` skill.

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data.
- No existing `dictionary_attached` output.
- No pre-exposed grouping keys (prevents shortcut paths).

## Workflow
1. Call `index_accounts` to establish account linkage.
2. [reuse skill: load-dictionary | when: dictionary not attached | provides: dictionary context]
3. Apply `map_lines` to assign reporting lines to original postings.
4. Publish only after `mapped_rows` is generated, confirmed by `publication_accepted`.

## Verification
Check that `dictionary_attached` appears in `available_outputs` after reuse, and `mapped_rows` is present for publication.

## Constraints / Guardrails
- Requires `account_index` to be present in `starting_stock` or available_outputs.
- Cannot proceed without successful dictionary attachment via reuse.
- Failure to meet prerequisites voids the candidate irreversibly.
- Explicitly avoids alternative paths with pre-exposed grouping keys.

## Output
`mapped_rows` output, confirming reporting-line assignment is complete and ready for publication.
