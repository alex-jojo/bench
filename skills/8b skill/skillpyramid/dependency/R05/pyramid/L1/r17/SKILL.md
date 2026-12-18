---
name: dependency-r05-r17
description: |
  Generate mapped rows by attaching the account dictionary and applying mapping logic for reporting-line detail.
---

# Dependency R05 R17: Mapped Rows Generation

## Purpose
Produce `mapped_rows` by attaching the account dictionary and applying mapping logic for reporting-line detail outputs.

## When to Use
When the deliverable explicitly requires `mapped_rows` (e.g., reporting-line detail). This skill assumes the account dictionary is already attached via `load-dictionary`.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `account_index` from starting_stock (if required by tool constraints)

## Workflow
[reuse skill: load-dictionary | when: dictionary attachment required | provides: dictionary_attached]
1. Call `map_lines` to produce `mapped_rows`
2. Verify `mapped_rows` appears in `available_outputs` via `inspect`

## Verification
Confirm `mapped_rows` is in `available_outputs` after `map_lines` execution. Failure to produce this output voids the candidate.

## Constraints / Guardrails
- Mandatory prerequisite: `load-dictionary` must be executed first to ensure dictionary linkage
- Single-use operation: Cannot reapply `map_lines` if already performed
- Tool-specific: Only produces `mapped_rows`; no other outputs

## Output
`mapped_rows` - Mapped reporting lines for detailed analysis and publication
