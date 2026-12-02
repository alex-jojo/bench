---
name: dependency-r11-r16
description: |
  Ensure `expand-group-output` is called before `map_lines` to resolve group expansion prerequisites
---

### Dependency on `expand-group-output` for `map_lines` Success

**Purpose**  
Establish a prerequisite workflow that explicitly calls `expand-group-output` before attempting `map_lines`, ensuring required group expansions are materialized.

**When to Use**  
Use this skill when `map_lines` fails due to missing group expansions (e.g., `account_expanded`, `store_expanded`, or `period_expanded`). It ensures the necessary expanded group output is generated before mapping operations.

**Inputs / Expected Context**  
- The worksheet must contain `dictionary_attached` (via `load_dictionary`).  
- No intermediate steps (e.g., indexing, aggregation) are required for the deliverable.  
- The target group (account, store, or period) must be explicitly specified for expansion.  

**Workflow**  
1. **Trigger Group Expansion**:  
   [reuse skill: expand-group-output | when: group expansion needed | provides: expanded group output]  
   - Specify the target group (e.g., `account`, `store`, or `period`) to expand.  
2. **Verify Expansion Output**: Confirm the corresponding expanded output (e.g., `account_expanded`) appears in `available_outputs`.  
3. **Proceed with Mapping**: Execute `map_lines` after ensuring the expanded group is materialized.  

**Verification**  
- Check that the expanded group output (e.g., `account_expanded`) is present in `available_outputs`.  
- Confirm `map_lines` succeeds without prerequisite errors after expansion.  

**Constraints / Guardrails**  
- Only supports direct expansion of one group at a time (account, store, or period).  
- Does not handle workflows requiring multiple expansions or intermediate steps (e.g., indexing, aggregation).  
- The expanded output must be the sole prerequisite for `map_lines`; additional outputs are not supported.  

**Output**  
- The expanded group output (`account_expanded`, `store_expanded`, or `period_expanded`) materialized on the worksheet.  
- Successful execution of `map_lines` after expansion.
