---
name: dependency-r10-r02
description: |
  Expand Period for Period Key Materialization
---

### Skill: Expand Period for Period Key Materialization  
**Purpose**  
Materialize the `period_expanded` deliverable by reusing the atomic group expansion and publication operation.

**When to Use**  
When the deliverable explicitly requires `period_expanded` and no other grouping expansions or intermediate steps are needed.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- The grouping key `period` to expand  
- No prerequisites like `mapped_rows` or `account_index` required for this atomic step  

**Workflow**  
1. **Delegate to reusable operation**:  
   [reuse skill: expand-group-and-publish | when: period_expanded | provides: group expansion and publication]  
   This handles the core atomic operation of expanding the `period` group and finalizing with publication.  

**Verification**  
Confirm the `period_expanded` output appears in `available_outputs` before publication. Publication succeeds only if the expanded output is valid and no prerequisites are missing for the deliverable.

**Constraints / Guardrails**  
- **Single Expansion Only**: This operation is strictly for expanding the `period` group. Other groupings or additional steps (e.g., `map_lines`, `aggregate`) must be handled in separate skills.  
- **No Reusability**: Cannot be applied to workflows requiring intermediate outputs like `mapped_rows` or `store_totals`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `period_expanded` output and a finalized worksheet ready for submission.
