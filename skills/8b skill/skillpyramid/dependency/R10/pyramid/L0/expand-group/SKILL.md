---
name: expand-group
description: |
  Expand a single group (store, period, or account) to produce the corresponding expanded output.
---

### Direct Group Expansion
**Purpose**  
Expand a single group (store, period, or account) directly to generate the required expanded output (`store_expanded`, `period_expanded`, or `account_expanded`). This operation bypasses intermediate steps and is the core reusable capability shared by the source skills.

**When to Use**  
- When the deliverable explicitly requires one of the expanded group outputs (`store_expanded`, `period_expanded`, or `account_expanded`).  
- When no additional grouping or mapping operations are needed.  

**Inputs / Expected Context**  
- The worksheet must contain the necessary preconditions (e.g., `dictionary_attached` for account expansion).  
- The target output must be one of the expanded group outputs.  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion needed | provides: direct group expansion]  
   Apply the appropriate `expand_*` tool (`expand_store`, `expand_period`, or `expand_account`) to the group.  
2. Verify the expanded group output is available in `available_outputs`.  
3. Publish the worksheet once the expanded group meets the deliverable criteria.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs`.  
- Ensure publication succeeds after the expanded group is available.  

**Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after the required output is already present.  
- Requires the group to be the outermost remaining group in the worksheet.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

**Output**  
- The expanded group output (`store_expanded`, `period_expanded`, or `account_expanded`) directly satisfies the deliverable.
