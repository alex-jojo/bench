---
name: dependency-r02-r09
description: |
  Ensure `dictionary_attached` is produced before publication by reusing foundational dictionary and index operations.
---

### Provisional Skill: Dictionary Attachment Requirement with Reuse  
**Purpose**  
Ensure `dictionary_attached` is produced before publication by reusing foundational dictionary and index operations.  

**When to Use**  
When the worksheet requires `dictionary_attached` as a prerequisite for operations like `expand_account` or `map_lines`, and `account_index` is needed for downstream processing.  

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. **Inspect**: Apply `inspect` to read available outputs and remaining resources.  
2. **Expand Account**: Apply `expand_account` to open the account group.  
3. **Load Dictionary and Index Accounts**: [reuse skill: load-dictionary-and-index-accounts | when: dictionary and index needed | provides: dictionary_attached and account_index]  
4. **Publish**: Apply `publish` to submit the worksheet.  

**Verification**  
Confirm `dictionary_attached` and `account_index` are present in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- Must use the canonical `load-dictionary-and-index-accounts` skill for shared operations.  

**Output**  
Provides `dictionary_attached` and `account_index`, enabling downstream operations like expansion, mapping, and aggregation.
