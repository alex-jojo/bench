---
name: dependency-r10-r16
description: |
  Enforce prerequisite order for mapping operations
---

### Provisional Skill: **Prerequisite Order for Mapping**

**Purpose**  
Enforce the mandatory sequence of `index_accounts` before `map_lines` to produce `mapped_rows`, which is required for `store_totals`.

**When to Use**  
- When the deliverable requires `mapped_rows` and `index_accounts` is not already present.  
- When `map_lines` must be applied after account indexing to avoid `candidate_void` errors.  

**Inputs / Expected Context**  
- The worksheet must contain `source_rows` and `dictionary_attached` for mapping.  
- The `index_accounts` tool must be available for execution.  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion needed | provides: store/period/account expansion]  
2. Execute `index_accounts` to build the batch index linking accounts to supplier records.  
3. Verify `account_index` is available in `available_outputs`.  
4. Apply `map_lines` to assign reporting lines to original postings.  
5. Confirm `mapped_rows` is produced and publication succeeds.  

**Verification**  
- Ensure `account_index` appears in `available_outputs` before `map_lines`.  
- Validate `mapped_rows` is generated and publication completes without errors.  

**Constraints / Guardrails**  
- This rule enforces `index_accounts` as a mandatory prerequisite for `map_lines`.  
- Cannot be used if `expand-group` operations or `store_totals` are already present.  
- Requires the group to be the outermost remaining group in the worksheet.  

**Output**  
- The `mapped_rows` output directly satisfies the deliverable, enabling subsequent aggregation to `store_totals`.
