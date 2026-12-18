---
name: dependency-r03-r10
description: |
  Generate mapped_rows by expanding account and period groups, indexing accounts, and mapping lines using expand-group.
---

### Generate Mapped Rows
**Purpose**  
Produce `mapped_rows` by expanding account and period groups, building an account index, and mapping lines using the expanded data.

**When to Use**  
Use this skill when `dictionary_attached` is already available in starting_stock and `store_expanded` is pre-existing. It assumes sequential account and period expansion without store expansion.

**Inputs / Expected Context**  
- `dictionary_attached` must be present in starting_stock.  
- `store_expanded` must already exist on the worksheet.  
- No prior mapping or indexing steps are required.  

**Workflow**  
1. [reuse skill: expand-group | when: expand account | provides: account_expanded]  
2. [reuse skill: index_accounts | when: build account index | provides: account_index]  
3. [reuse skill: expand-group | when: expand period | provides: period_expanded]  
4. [reuse skill: map_lines | when: map lines | provides: mapped_rows]  
5. [reuse skill: publish | when: confirm mapped_rows | provides: published]  

**Verification**  
Confirm `mapped_rows` appears in `available_outputs` after step 4. Ensure no redundant expansions occur since `store_expanded` is already present.  

**Constraints / Guardrails**  
- Cannot handle missing `dictionary_attached` or absent `store_expanded`.  
- Assumes account and period expansions are independent and can be reordered.  
- Does not support expanding multiple groups simultaneously or additional post-expansion steps.  

**Output**  
The final worksheet contains `mapped_rows` and is published for delivery.
