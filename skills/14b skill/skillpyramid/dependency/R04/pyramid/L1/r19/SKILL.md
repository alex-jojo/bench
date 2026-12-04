---
name: dependency-r04-r19
description: |
  Provisional Skill: Dictionary Attachment Requirement with Expansion Delegation
---

# Dictionary Attachment Requirement with Expansion Delegation

## Purpose
Ensure dictionary attachment is fulfilled when deliverables explicitly target dictionary outputs, while delegating group-expansion logic to a shared pattern.

## When to Use
When the worksheet contains the supplier's batch and the deliverable explicitly requests `dictionary_attached` without needing additional processing steps like mapping or aggregation.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present in the worksheet.
- The target output `dictionary_attached` is explicitly requested in the work order.
- No prerequisites (e.g., `mapped_rows`, `account_index`) are required for the task.

## Workflow
1. [reuse skill: expand-group-for-output-materialization | when: deliverable explicitly targets group-expanded output | provides: materialize group-expanded output]
2. Verify that the supplier's batch (`base_worksheet`) is present in the worksheet.
3. Confirm that the deliverable explicitly requires `dictionary_attached` and no further processing steps (e.g., mapping, aggregation) are mandated.
4. Apply the `load_dictionary` tool to generate the `dictionary_attached` output directly, as expansion tools do not produce this result.
5. Confirm the presence of `dictionary_attached` in `available_outputs` before proceeding to publication.

## Verification
- Inspection confirms the presence of the required `dictionary_attached` output in `available_outputs`.
- No further processing steps (e.g., `map_lines`, `aggregate`) are needed for the deliverable.

## Constraints / Guardrails
- This operation is void if applied when the deliverable requires additional processing steps (e.g., mapping, aggregation).
- The worksheet must already contain the supplier's batch (`base_worksheet`).
- The target output `dictionary_attached` must be explicitly requested and not a subcomponent of a larger deliverable.
- The `expand-group-for-output-materialization` skill is only relevant for deliverables targeting group-expanded outputs (`store_expanded`, `account_expanded`, or `period_expanded`), not for dictionary attachment.
