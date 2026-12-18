---
name: dependency-r01-r11
description: |
  Expand Store Requires Mapped Rows and Group Expansion
---

# Provisional Skill: Expand Store Requires Mapped Rows

## Purpose
Expand the store group using the `expand-group` skill, which requires `mapped_rows` to be available in the worksheet.

## When to Use
When the deliverable requires `store_expanded` and the base worksheet contains unprocessed source data (`source_rows`) that must first be mapped to reporting lines (`mapped_rows`).

## Inputs / Expected Context
- `mapped_rows` must be present in `available_outputs` before invoking `expand-group`.
- The base worksheet contains unprocessed source data (`source_rows`).
- `available_outputs` must not include `store_expanded`.

## Workflow
1. **Check Prerequisites**: Confirm `mapped_rows` exists in `available_outputs` via `inspect`. If missing, void the candidate.
2. **Invoke Expand-Group**: Use [reuse skill: expand-group | when: expand store | provides: store expansion] to generate `store_expanded`.
3. **Verify Availability**: Confirm `store_expanded` appears in `available_outputs` via `inspect`.
4. **Publish**: If the deliverable requires only `store_expanded`, publish immediately after expansion.

## Verification
Ensure `store_expanded` is present in `available_outputs` and matches the deliverable requirements.

## Constraints / Guardrails
- **Mapped Rows Dependency**: Requires `mapped_rows` to be available; otherwise, the candidate voids.
- **Single Group Expansion**: Only one group can be expanded per call. Multiple groups require sequential calls.
- **No Redundancy**: Reapplying `expand-group` on an already expanded group voids the candidate.

## Output
The `store_expanded` group as a standalone output, derived via `expand-group` after confirming `mapped_rows` availability.
