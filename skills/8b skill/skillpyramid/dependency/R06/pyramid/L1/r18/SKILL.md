---
name: dependency-r06-r18
description: |
  Provisional Skill: Store Expansion Requirement with Reuse
---

### Provisional Skill: Store Expansion Requirement with Reuse  
**Supported Rule**: The deliverable "store_expanded" is a mandatory output for successful publication. Expanding only account and period groups (as done in trajectory R18) is insufficient.  
**Applicability**: This rule applies when the target requires "store_expanded" and the starting_stock includes prerequisites like "base_worksheet", "dictionary_attached", and "account_index".  
**Unresolved Case**: The trajectory did not attempt "expand_store", leaving uncertainty about whether store expansion could have been deferred or combined with other steps.  
**Evidence**:  
- Trajectory R18 failed publication due to missing "store_expanded" (terminal task_success: false).  
- Available outputs after step 3 included "period_expanded" but not "store_expanded", confirming its absence.  
**Alternative Explanation**: The order of operations (e.g., expanding store before account/period) might affect outcomes, but the evidence does not test this.  
**Ruled Out**: Expanding account and period alone cannot satisfy the target deliverable.

## Purpose
Ensure store expansion is performed to satisfy deliverables requiring "store_expanded" through reuse of the direct-group-expansion skill.

## When to Use
When the deliverable explicitly requires "store_expanded" and the worksheet contains "base_worksheet", "dictionary_attached", and "account_index".

## Inputs / Expected Context
- A worksheet containing the base batch and required prerequisites (e.g., `base_worksheet`, `dictionary_attached`, `account_index`).
- A trigger indicating store expansion is needed for deliverable compliance.

## Workflow
1. [reuse skill: direct-group-expansion | when: store expansion required | provides: store_expanded]
2. Verify the expanded store output (`store_expanded`) is available in `available_outputs`.
3. Publish the worksheet if the deliverable is satisfied by the expanded store alone.

## Verification
Confirm the expanded store output (`store_expanded`) is present in `available_outputs` and matches the required deliverable.

## Constraints / Guardrails
- **Single-use processing**: Applying the expansion tool again after the output is available voids the candidate.
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.
- **No intermediate steps**: This operation bypasses indexing, mapping, or aggregation unless explicitly required by the deliverable.

## Output
The expanded store output (`store_expanded`) directly satisfying the deliverable.
