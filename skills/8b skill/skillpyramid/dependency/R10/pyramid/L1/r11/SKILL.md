---
name: dependency-r10-r11
description: |
  Provisional Skill: Group Expansion Prerequisites
---

### Provisional Skill: Group Expansion Prerequisites  
**Purpose**  
Ensure prerequisite operations are completed before invoking the group expansion and publication workflow.

**When to Use**  
When expanding a group (e.g., `period_expanded`) requires prior completion of operations like `load_dictionary` and `index_accounts` to avoid irreversible failures.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- Completion of prerequisite operations (`load_dictionary`, `index_accounts`)  
- No intermediate outputs like `mapped_rows` or `store_totals` required  

**Workflow**  
1. **Verify Prerequisites**: Confirm `load_dictionary` and `index_accounts` are completed.  
2. **Expand Group**:  
   [reuse skill: expand-group-and-publish | when: group expansion required | provides: direct output generation]  
   - The referenced skill handles the specific expansion (e.g., `expand_period`) and publication.  
3. **Finalize**: Publication ends the order after valid output (e.g., `period_expanded`) appears in `available_outputs`.  

**Verification**  
Confirm the referenced skill successfully generates the target output (e.g., `period_expanded`) and completes publication without voiding the candidate.  

**Constraints / Guardrails**  
- **Prerequisite Dependency**: Fails if `load_dictionary` or `index_accounts` are missing.  
- **Single Workflow**: Cannot be applied to workflows requiring intermediate steps like mapping or aggregation.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The expanded group output (e.g., `period_expanded`) and a finalized worksheet ready for submission.
