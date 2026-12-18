---
name: dependency-r02-r05
description: |
  Assign reporting lines to source rows by reusing foundational dictionary and index operations
---

### Reporting-Line Assignment Workflow  
**Purpose**  
Assign reporting lines to source rows by reusing foundational dictionary and index operations for data preparation and mapping.

**When to Use**  
When the worksheet requires `mapped_rows` as output and foundational operations like `load_dictionary`, `index_accounts`, `expand_account`, and `map_lines` are needed in sequence.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch.  
- No prior `dictionary_attached` or `account_index` outputs.  
- `source_rows` may be absent, requiring `expand_account` to unlock them.  

**Workflow**  
1. [reuse skill: load-dictionary-and-index-accounts | when: starting_stock lacks dictionary_attached or account_index | provides: dictionary_attached, account_index]  
2. If `source_rows` are not available:  
   - Apply `expand_account` to unlock `source_rows`  
3. Apply `map_lines` to assign reporting lines to `source_rows`  
4. Once `mapped_rows` is generated, use `publish` to finalize the deliverable  

**Verification**  
Confirm `mapped_rows` is present in `available_outputs` after execution.  
Validate `dictionary_attached` and `account_index` are available from the reused skill.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- Skips `expand_account` only if `source_rows` are already present.  

**Output**  
Provides `mapped_rows` as the deliverable, with foundational outputs `dictionary_attached` and `account_index` sourced from the reused skill.
