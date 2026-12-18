---
name: dependency-r03-r15
description: |
  Map original postings to reporting lines using expanded group data
---

### Map Postings to Reporting Lines
**Purpose**  
Assign reporting lines to original postings using expanded group data as a prerequisite.

**When to Use**  
Use this skill when mapping requires expanded group outputs (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) to generate `source_rows` for `map_lines`.

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and a dictionary attachment (`dictionary_attached`).  
- The required group expansion (store, account, or period) must be explicitly performed via `expand-group` before this skill.  

**Workflow**  
1. [reuse skill: expand-group | when: account expansion needed | provides: account_expanded]  
2. Apply `map_lines` to assign reporting lines to original postings using `source_rows` derived from expanded group outputs.  
3. Verify `mapped_rows` is available in `available_outputs` after mapping completes.  

**Verification**  
Confirm `mapped_rows` appears in `available_outputs` and that `source_rows` were successfully generated via prior expansion steps.  

**Constraints / Guardrails**  
- Requires explicit group expansion via `expand-group` before execution.  
- Cannot operate without `dictionary_attached` or expanded group outputs.  
- Limited to mapping workflows where `source_rows` are explicitly derived from group expansions.  

**Output**  
The mapped reporting rows (`mapped_rows`) are available for subsequent processing.
