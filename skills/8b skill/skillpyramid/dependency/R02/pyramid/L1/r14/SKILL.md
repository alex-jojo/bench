---
name: dependency-r02-r14
description: |
  Prevent redundant dictionary loading by reusing foundational dictionary and index setup
---

### Avoid Redundant Dictionary Loading

**Purpose**  
Prevent unnecessary reprocessing of `dictionary_attached` and `account_index` by reusing the canonical `load-dictionary-and-index-accounts` skill.

**When to Use**  
When `dictionary_attached` or `account_index` might be missing from `available_outputs`, but `starting_stock` contains the supplier's batch.

**Inputs / Expected Context**  
- `starting_stock` includes supplier batch and unprocessed data  
- `available_outputs` may lack `dictionary_attached` or `account_index`  
- No prior `load_dictionary` or `index_accounts` operations performed  

**Workflow**  
1. **Check Availability**: Verify if `dictionary_attached` and `account_index` exist in `available_outputs`  
2. **Reuse Foundation**: If missing, apply `[reuse skill: load-dictionary-and-index-accounts | when: dictionary_missing | provides: dictionary_and_index]`  
3. **Proceed Safely**: Continue with downstream operations knowing foundational outputs are guaranteed  

**Verification**  
Confirm `dictionary_attached` and `account_index` are present in `available_outputs` after execution  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain supplier batch  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate)  
- Cannot be applied after `dictionary_attached` is already present  

**Output**  
Guarantees `dictionary_attached` and `account_index` are available for downstream operations like expansion, mapping, and aggregation
