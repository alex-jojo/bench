---
name: dependency-r01-r20
description: |
  Expand store and account groups using reusable expand-group skill, map lines, aggregate, and publish worksheet.
---

# Expand Store and Account Groups

## Purpose
Expand store and account groups via reusable expand-group skill, map financial lines, aggregate totals, and publish worksheet.

## When to Use
When the deliverable requires expanding both store and account groups, followed by line mapping and aggregation. Requires dictionary attachment and initial group expansion.

## Inputs / Expected Context
- Attached dictionary (`dictionary_attached`)
- Base worksheet with supplier batch
- No pre-existing `store_expanded` or `account_expanded` in `available_outputs`

## Workflow
1. **Load Dictionary**: Attach account dictionary via `load_dictionary` to enable mapping.
2. **Expand Store**: [reuse skill: expand-group | when: expand store | provides: store_expanded] to expose store group.
3. **Expand Account**: [reuse skill: expand-group | when: expand account | provides: account_expanded] to expose account group.
4. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, requiring expanded groups.
5. **Aggregate Totals**: Apply `aggregate` to generate `store_totals` for publication.
6. **Publish**: Submit worksheet with `store_totals` if deliverable requires aggregated outputs.

## Verification
Confirm `store_expanded` and `account_expanded` appear in `available_outputs` after expansion. Validate `store_totals` generation before publication.

## Constraints / Guardrails
- **Sequential Expansion**: Store and account expansions must occur before mapping.
- **No Redundancy**: Cannot re-express already expanded groups.
- **Dictionary Dependency**: Requires successful `load_dictionary` before expansion.

## Output
Worksheet with `store_expanded`, `account_expanded`, `mapped_rows`, and `store_totals` for publication.
