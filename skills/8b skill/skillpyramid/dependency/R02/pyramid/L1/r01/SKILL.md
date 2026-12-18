---
name: dependency-r02-r01
description: |
  Expand period group after initializing dictionary and index operations using a shared foundational skill
---

### Period Expansion with Dictionary Setup

**Purpose**  
Expand the period group directly to produce `period_expanded` when no additional grouping or mapping is required, after initializing foundational dictionary and index operations via a shared skill.

**When to Use**  
When the target is to materialize the period key on records, and no additional grouping (e.g., store or account) is required. This skill assumes the base worksheet contains ungrouped data and requires dictionary setup for expansion.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. **Initialize Dictionary and Index**: [reuse skill: load-dictionary-and-index-accounts | when: period expansion needed | provides: dictionary and index]  
2. **Expand Period**: If `period_expanded` is required and the base worksheet is available, apply `expand_period` to open the period group.  
3. **Publish**: Submit the worksheet for delivery once `period_expanded` is confirmed in `available_outputs`.  

**Verification**  
Confirm `dictionary_attached`, `account_index`, and `period_expanded` are present in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- Assumes no additional grouping (e.g., `store_expanded`) is required.  

**Output**  
Provides `period_expanded` for direct publication, with foundational dictionary and index operations completed via the shared skill.
