---
name: dependency-r09-r11
description: |
  Provisional Skill: Period Expansion Prerequisites using shared expand-group operation
---

### Provisional Skill: Period Expansion Prerequisites

**Supported Rule:**  
Period expansion requires the worksheet to have the period group exposed as the outermost remaining group, leveraging the shared `expand-group` operation to produce `period_expanded`.

**Applicability:**  
This rule applies to work orders requiring `period_expanded` as a deliverable, where the base worksheet contains a supplier batch and starting_stock includes `base_worksheet`. It assumes the period group is not already expanded or voided by prior operations.

**Observations from Trajectory R11:**  
- **Step 4** failed with `candidate_void` when `expand_period` was attempted, indicating a prerequisite was unmet.  
- The failure rules out the possibility of applying `expand_period` in this context without first ensuring the period group is the outermost exposed group and that prior steps (e.g., `load_dictionary`, `index_accounts`) are completed.  
- The example does not confirm whether the period group was exposed or if other dependencies (e.g., unmentioned group states) were missing.

**Unresolved Cases:**  
- The exact prerequisite for `expand_period` is untested. It could depend on group exposure order, data readiness, or unobserved state checks.  
- Alternative explanations for the failure include:  
  - The period group was not exposed (e.g., another group like `store` or `account` was expanded first).  
  - The base worksheet lacked required metadata for period expansion.  
  - A missing intermediate step (e.g., `map_lines` or `load_dictionary`) indirectly invalidated the operation.  

**Caveat:**  
A single failure (e.g., R11) cannot establish an "always" or "never" rule. The skill highlights a dependency pattern but does not confirm all conditions.

## Workflow
1. [reuse skill: expand-group | when: period expansion required | provides: period_expanded]
2. Verify `period_expanded` appears in `available_outputs` after expansion.

## Constraints / Guardrails
- The period group must be the outermost remaining group.
- This operation is single-use and voids the candidate if reapplied.
- Must be used after `load_dictionary` and `index_accounts` complete.
- Depends on the shared `expand-group` operation for group expansion.

## Output
The `period_expanded` output as required by the deliverable.
