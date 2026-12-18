---
name: dependency-r03-r17
description: |
  Map source accounts to reporting lines using indexed data and dictionary linkage, delegating group expansion to the reusable `expand-group` skill.
---

### Map Lines
**Purpose**  
Assign reporting lines to original postings using indexed account data and dictionary mappings, with group expansion handled by the shared `expand-group` skill.

**When to Use**  
Use this skill when you need to produce `mapped_rows` from indexed accounts and an attached dictionary. It is applicable after `index_accounts` and `dictionary_attached` are completed, with group expansion prerequisites handled by `expand-group`.

**Inputs / Expected Context**  
- The worksheet must contain `index_accounts` (step 2) and `dictionary_attached` (from `starting_stock`).  
- The `expand-group` skill must be available to handle prerequisite group expansions.  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion needed | provides: expanded group context]  
2. Verify `expand-group` produces required group expansion (e.g., `store_expanded`, `account_expanded`, or `period_expanded`).  
3. Apply `map_lines` to assign reporting lines to source accounts using indexed data.  
4. Confirm `mapped_rows` is generated and available in `available_outputs`.  

**Verification**  
Check that `mapped_rows` appears in `available_outputs` after `map_lines` is executed.  

**Constraints / Guardrails**  
- Requires prior completion of `index_accounts` and `dictionary_attached`.  
- Cannot handle workflows requiring additional group expansions beyond `expand-group`.  
- `aggregate` is explicitly excluded as it produces `store_totals` unrelated to `mapped_rows`.  

**Output**  
The `mapped_rows` output is available for subsequent processing or publication.
