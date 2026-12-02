---
name: dependency-r10-r06
description: |
  Sequential Processing for Reporting-Line Assignment with Reused Group Expansion
---

### Sequential Processing for Reporting-Line Assignment with Reused Group Expansion  
**Purpose**  
Produce `mapped_rows` by sequentially applying required tools, reusing the `expand-group` skill for direct group expansion when needed.  

**When to Use**  
- When the deliverable requires `mapped_rows` and preloaded expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) are available.  
- When the workflow includes direct group expansion as a prerequisite for mapping.  

**Inputs / Expected Context**  
- The worksheet must contain a valid account dictionary (`dictionary_attached`).  
- Preloaded expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) must be available.  
- The `source_rows` and `account_index` must be present for `map_lines`.  

**Workflow**  
1. **Expand Group**: [reuse skill: expand-group | when: group expansion required | provides: expanded group output]  
2. **Index Accounts**: Use `index_accounts` to build the batch index linking accounts to supplier keys.  
3. **Map Lines**: Assign reporting lines to original postings using `map_lines`.  
4. **Publish**: Submit the worksheet with `mapped_rows` as the deliverable.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs`.  
- Validate `mapped_rows` is generated and publication succeeds.  

**Constraints / Guardrails**  
- Irreversible: Applying an operation already performed voids the candidate.  
- Cannot be used for aggregated outputs (`store_totals`) or unexpanded groups.  
- Requires the group to be the outermost remaining group in the worksheet.  

**Output**  
- The `mapped_rows` deliverable, produced through sequential processing with reused group expansion.
