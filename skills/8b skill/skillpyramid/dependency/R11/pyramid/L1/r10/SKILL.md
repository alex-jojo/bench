---
name: dependency-r11-r10
description: |
  Produce mapped_rows by expanding period group and indexing accounts before mapping lines.
---

### Produce Mapped Rows

**Purpose**  
Generate `mapped_rows` by first expanding the period group and building the account index, then applying the mapping operation.

**When to Use**  
Use this skill when the target output is `mapped_rows` and the initial worksheet lacks `period_expanded` or `account_index`. It assumes the period expansion is required but does not handle store expansion or aggregation.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and `dictionary_attached` if accounts require mapping.  
- No intermediate outputs like `store_expanded` are required for this workflow.  
- The `expand-group-output` skill is available for expanding the period group.  

**Workflow**  
1. **Expand Period Group**:  
   [reuse skill: expand-group-output | when: expand period | provides: period_expanded]  
   Use the shared `expand-group-output` skill to materialize `period_expanded` for the worksheet.  
2. **Build Account Index**:  
   Execute `index_accounts` to create the mapping reference for account-to-key relationships.  
3. **Map Lines**:  
   Apply `map_lines` to assign reporting lines to original postings using the indexed accounts.  

**Verification**  
- Confirm `period_expanded` is added to `available_outputs` after step 1.  
- Validate `account_index` exists before step 3.  
- Ensure `mapped_rows` appears in `available_outputs` after mapping.  

**Constraints / Guardrails**  
- Only supports period expansion via the shared skill; store expansion is not handled here.  
- Requires `dictionary_attached` for account mapping, but does not manage dictionary attachment.  
- Assumes `index_accounts` is valid and does not verify its correctness.  

**Output**  
- The `mapped_rows` output materialized on the worksheet.  
- The worksheet remains unmodified beyond the required mapping steps.
