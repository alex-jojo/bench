---
name: load-dictionary-and-index-accounts
description: |
  Load the account dictionary and create the account index, foundational steps for data processing workflows.
---

### Load Dictionary and Index Accounts

**Purpose**  
Initialize the account dictionary and generate the account index, enabling subsequent data processing steps like expansion and mapping.

**When to Use**  
When the worksheet requires `dictionary_attached` and `account_index` as prerequisites for operations like `expand_account`, `map_lines`, or `aggregate`.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary to the worksheet.  
2. **Index Accounts**: Use `index_accounts` to create `account_index`, linking source accounts to supplier records.  

**Verification**  
Confirm `dictionary_attached` and `account_index` are present in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  

**Output**  
Provides `dictionary_attached` and `account_index`, enabling downstream operations like expansion, mapping, and aggregation.

[reuse skill: load-dictionary-and-index-accounts | when: dictionary_attachment_required | provides: foundational_data_prerequisites]
