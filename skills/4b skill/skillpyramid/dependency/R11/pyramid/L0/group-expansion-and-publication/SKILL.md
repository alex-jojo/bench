---
name: group-expansion-and-publication
description: |
  A high-level skill for managing deliverables requiring group expansion (account, store, or period) and publication to achieve target outputs through structured workflow and validation.
---

# Group Expansion and Publication

## Purpose
Orchestrate deliverables that require expanding a specific group (account, store, or period) and publishing the worksheet to meet target outputs, ensuring minimal processing and valid workflow.

## When to Use
When a work order requires expanding a group (account, store, or period) and publishing the worksheet to generate expanded group outputs (account_expanded, store_expanded, period_expanded) or aggregated totals (store_totals).

## Inputs / Expected Context
- A group type to expand (account, store, or period)
- The required deliverable output (e.g., account_expanded, store_expanded, period_expanded, store_totals)
- The worksheet's current state, including available outputs and prerequisites

## Workflow
1. **Expand the specified group**: Use the appropriate tool (`expand_account`, `expand_store`, or `expand_period`) to materialize the required group expansion output.
2. **Validate prerequisites**: Ensure all prerequisites for the group expansion are met and the group is expandable and exposed in the worksheet.
3. **Publish the worksheet**: Submit the worksheet for the deliverable after the group expansion is complete, confirming the required output is present and no conflicting operations have invalidated the worksheet.

## Verification
- Confirm the required group expansion output is available in the worksheet.
- Validate that the publication is accepted, indicating the worksheet meets the deliverable criteria.

## Constraints / Guardrails
- The group must be expandable and exposed in the worksheet.
- All prerequisites for the group expansion must be met before publishing.
- Publication is only valid when the required output is present and no conflicting operations (e.g., aggregation) have invalidated the worksheet.

## Output
The deliverable output achieved through group expansion and publication, such as expanded group outputs or aggregated totals.
