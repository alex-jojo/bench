---
name: dependency-r05-r06
description: |
  Generate mapped_rows for reporting-line detail by reusing the dictionary attachment operation and applying mapping logic.
---

# Dependency R05 R06: Mapped Rows Generation

## Purpose
Generate `mapped_rows` for reporting-line detail by reusing the dictionary attachment operation and applying mapping logic.

## When to Use
When the worksheet requires `mapped_rows` with pre-existing expanded groups and missing `dictionary_attached`.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `dictionary_attached` from starting_stock (if required by tool constraints)

## Workflow
1. [reuse skill: load-dictionary | when: dictionary_attached needed | provides: account dictionary linkage]
2. Call `map_lines` to produce `mapped_rows`
3. Call `publish` to submit the worksheet

## Verification
Confirm `mapped_rows` appears in `available_outputs` after `map_lines` execution. Failure to produce this output voids the candidate.

## Constraints / Guardrails
- Single-use operation: Cannot be reapplied if already performed
- Mandatory prerequisite: Requires `dictionary_attached` before mapping
- Tool-specific: Only produces `mapped_rows`; no other outputs

## Output
`mapped_rows` - Reporting-line detail mapped from source postings using dictionary linkage
