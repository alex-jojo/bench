---
name: dependency-r10-r20
description: |
  Provisional Skill: Validate worksheet state before publishing if source_rows is available and no further processing is required.
---

### Provisional Skill:  
**If `source_rows` is available in the worksheet and no further processing is required for the deliverable, publish immediately using prerequisite validation.**  

#### Observations from Trajectory R20:  
- **Established Conditions**:  
  - `source_rows` became available after step 3 (`expand_account`), indicating the prerequisite for the deliverable was met.  
  - The publication attempt at step 6 failed, but this occurred after additional steps (`map_lines`, `aggregate`) were applied, which may have introduced unnecessary complexity or conflicts.  

- **Untested Possibility**:  
  - Publishing at step 3 (when `source_rows` was first available) might have succeeded, as the deliverable explicitly required `source_rows` and no further processing steps were mandated.  

- **Evidence-Ruled-Out Cases**:  
  - Applying `aggregate` or `map_lines` before publication is unnecessary if `source_rows` already satisfies the deliverable. The failed publication at step 6 suggests these steps did not improve compliance with the target.  

#### Applicability:  
This rule applies when the deliverable explicitly requires `source_rows` and no further transformations are mandated. It avoids redundant processing and aligns with the "fewest calls" objective.  

#### Unresolved Cases:  
- Whether intermediate steps like `map_lines` or `aggregate` are required for implicit deliverable criteria (e.g., formatting, grouping) not explicitly stated in the work order.  
- Whether `source_rows` alone suffices for the target or if additional metadata (e.g., mapped lines) is implicitly required.  

**Citation**: Trajectory R20 (steps 3–6).

## Workflow
1. [reuse skill: inspect-and-validate-prerequisites | when: checking worksheet state | provides: prerequisite validation]
2. Confirm `source_rows` is available in the worksheet and no further processing steps are required for the deliverable.
3. If both conditions are satisfied, execute `publish` immediately to avoid unnecessary processing steps.

## Verification
- Confirm that `inspect-and-validate-prerequisites` was used to verify `source_rows` availability and deliverable requirements before publishing.
- Ensure no redundant operations (`map_lines`, `aggregate`) were applied when `source_rows` alone sufficed for the deliverable.

## Constraints / Guardrails
- Skip any processing steps (`map_lines`, `aggregate`) if `source_rows` already satisfies the deliverable.
- Avoid applying operations with unmet prerequisites (e.g., `aggregate` without `mapped_rows`) to prevent voiding the candidate.
