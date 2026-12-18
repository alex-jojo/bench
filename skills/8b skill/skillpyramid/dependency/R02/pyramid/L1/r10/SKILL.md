---
name: dependency-r02-r10
description: |
  Generate mapped rows and publish deliverable using shared foundational operations
---

### Generate Mapped Rows and Publish

**Purpose**  
Create `mapped_rows` through expansion, indexing, and mapping steps, then publish the deliverable.

**When to Use**  
When the worksheet requires `mapped_rows` as the deliverable, with prerequisites `store_expanded`, `account_expanded`, and `account_index`.

**Inputs / Expected Context**  
- `starting_stock` includes supplier batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  
- `available_outputs` must contain `store_expanded` and `account_expanded` from prior expansions.  

**Workflow**  
1. [reuse skill: load-dictionary-and-index-accounts | when: load dictionary and index accounts | provides: dictionary_attached and account_index]  
2. Expand store group using `expand_store` to create `store_expanded`.  
3. Expand account group using `expand_account` to create `account_expanded`.  
4. Map lines to generate `mapped_rows` via `map_lines`.  
5. Publish the deliverable using `publish` once `mapped_rows` is available.  

**Verification**  
Confirm `dictionary_attached`, `account_index`, `store_expanded`, `account_expanded`, and `mapped_rows` appear in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- Must have `store_expanded` and `account_expanded` before mapping.  

**Output**  
Provides `mapped_rows` as the deliverable, with publication confirmed via `publish`.
