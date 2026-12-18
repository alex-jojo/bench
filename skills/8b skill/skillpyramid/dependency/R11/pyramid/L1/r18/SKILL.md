---
name: period-expansion-requirement
description: |
  Ensure period_expanded is generated via direct-group-expansion for deliverables requiring period group expansion.
---

# Period Expansion Requirement

## Purpose
Verify that period_expanded is produced using the direct-group-expansion skill when the deliverable requires period group expansion.

## When to Use
When the work order explicitly requires `period_expanded` as the deliverable and no other group expansions or processing steps are needed.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and available outputs.
- A deliverable requiring exactly `period_expanded` as the final output.
- No prerequisites like dictionary attachment or line mapping, unless explicitly required by the deliverable.

## Workflow
1. **Confirm Deliverable**: Verify the target deliverable explicitly requires `period_expanded`.
2. **Reuse Shared Skill**: [reuse skill: direct-group-expansion | when: period expansion needed | provides: period_expanded]
3. **Validate Output**: Confirm the worksheet contains `period_expanded` as the sole expanded group.
4. **Publish**: Submit the worksheet for publication once `period_expanded` is confirmed.

## Verification
- Check that `period_expanded` exists in the worksheet and no other group expansions (e.g., `account_expanded`, `store_expanded`) were performed.
- Ensure no intermediate steps (e.g., `map_lines`, `aggregate`) were applied, as they are unnecessary for direct expansion.

## Constraints / Guardrails
- **Specific to Period Expansion**: Only applies when the deliverable requires `period_expanded`; other group expansions must use their respective skills.
- **No Overlap with Other Skills**: Assumes the deliverable does not require multiple group expansions or downstream processing.
- **Dependent on Shared Skill**: Relies on `direct-group-expansion` to handle the actual group expansion logic.

## Output
The `period_expanded` output directly satisfying the deliverable, ready for publication.
