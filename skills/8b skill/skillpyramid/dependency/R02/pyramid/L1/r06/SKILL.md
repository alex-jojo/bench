---
name: dependency-r02-r06
description: |
  Generate mapped_rows through sequential tool application after reusing foundational dictionary and index operations
---

### Sequential Tool Application for Reporting-Line Mapping  
**Purpose**  
Generate `mapped_rows` as the deliverable by sequentially applying tools after reusing foundational steps to ensure `dictionary_attached` and `account_index` are available.  

**When to Use**  
- When the worksheet requires `mapped_rows` as the deliverable.  
- Assumes `starting_stock` includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Inputs / Expected Context**  
- `starting_stock` must contain the supplier's batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. **Reuse Foundation**: `[reuse skill: load-dictionary-and-index-accounts | when: load dictionary and index accounts | provides: dictionary_attached, account_index]` to ensure foundational outputs are available.  
2. **Map Lines**: Apply `map_lines` (producing `mapped_rows`) only after `account_index` is created via the reused skill.  
3. **Publish**: Submit the worksheet for publication once `mapped_rows` is generated.  

**Verification**  
Confirm `mapped_rows` exists in `available_outputs` and publication is accepted when it is present.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- `map_lines` or `publish` cannot proceed without `dictionary_attached` and `account_index`.  

**Output**  
Provides `mapped_rows` as the required deliverable, validated through publication.
