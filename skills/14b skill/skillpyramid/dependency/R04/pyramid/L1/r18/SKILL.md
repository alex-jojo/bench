---
name: dependency-r04-r18
description: |
  Provisional Skill: Expand Period Group for Period Key Materialization (Revised)
---

# Expand Period Group for Period Key Materialization

## Purpose
Materialize the period key on records as a standalone deliverable by reusing the shared group-expansion pattern for period-specific output materialization.

## When to Use
When the worksheet contains the supplier's batch and the deliverable explicitly requires `period_expanded` without needing additional processing steps like mapping or aggregation.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present in the worksheet.
- The deliverable explicitly requests `period_expanded` as the target output.
- No prerequisites (e.g., `mapped_rows`, `account_index`) are required for the task.

## Workflow
1. Confirm the deliverable explicitly targets `period_expanded` as the required output.
2. [reuse skill: expand-group-for-output-materialization | when: deliverable requires period_expanded | provides: period_expanded]
3. Verify `period_expanded` appears in `available_outputs` before proceeding to publication.

## Verification
- Inspection confirms the presence of `period_expanded` in `available_outputs`.
- No further processing steps (e.g., `map_lines`, `aggregate`) are needed for the deliverable.

## Constraints / Guardrails
- This operation is void if applied when the deliverable requires additional processing steps (e.g., mapping, aggregation).
- The worksheet must already contain the supplier's batch (`base_worksheet`).
- The target output must be explicitly requested as `period_expanded`, not as a subcomponent of a larger deliverable.

## Output
The period-expanded output (`period_expanded`) generated via the shared group-expansion pattern.
