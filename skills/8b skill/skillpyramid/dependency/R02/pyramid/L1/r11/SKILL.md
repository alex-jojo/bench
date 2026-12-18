---
name: dependency-r02-r11
description: |
  Ensure store expansion prerequisites are met by reusing foundational dictionary and index operations
---

### Provisional Skill: Store Expansion Prerequisites  
**Purpose**  
Validate and trigger `expand_store` only after foundational dictionary and index operations, ensuring prerequisite conditions for successful expansion.

**When to Use**  
When the worksheet requires `store_expanded` as an output and the `expand_store` tool must be applied **after** `load_dictionary` and `index_accounts`, with `base_worksheet` and `starting_stock` available.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- The worksheet must contain `dictionary_attached` and `account_index` from a prior operation (e.g., `load-dictionary-and-index-accounts`).  
- No prior `store_expanded` or conflicting operations that void the candidate.  

**Workflow**  
1. **Delegate to Shared Prerequisite**: Use `[reuse skill: load-dictionary-and-index-accounts | when: dictionary_attached and account_index | provides: foundational indexing]` to ensure required outputs are available.  
2. **Apply Expansion**: Use `expand_store` to open the store group, ensuring it occurs **before** expanding other groups (e.g., `account_expanded`, `period_expanded`).  

**Verification**  
Check that `store_expanded` appears in `available_outputs` after `expand_store` is applied, and no prerequisite violations occurred.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `expand_store` is applied without valid `dictionary_attached` and `account_index` (redundant operations void the candidate).  
- Cannot proceed if `store_expanded` was previously applied or if conflicting operations exist.  

**Output**  
Provides `store_expanded`, enabling downstream operations like `map_lines` or `aggregate` while preserving distinct workflows for other deliverables.
