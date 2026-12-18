---
name: dependency-r02-r02
description: |
  Materialize store_expanded after foundational dictionary and index setup
---

### Direct Expansion for Store Key Materialization with Foundational Setup  
**Purpose**  
Materialize the `store_expanded` output directly when the worksheet requires it, after ensuring foundational dictionary and index setup via a reuse reference.  

**When to Use**  
When the worksheet explicitly requires `store_expanded` and the base batch is available. This skill assumes `load-dictionary-and-index-accounts` has already been applied to provide `dictionary_attached` and `account_index`.  

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- `dictionary_attached` and `account_index` must already be present in `available_outputs` (via `load-dictionary-and-index-accounts`).  

**Workflow**  
1. **Reuse Foundational Setup**: [reuse skill: load-dictionary-and-index-accounts | when: dictionary_attached and account_index | provides: foundational setup]  
2. **Expand Store Group**: Apply `expand_store` to open the exposed store group.  
3. **Verify Output**: Confirm `store_expanded` appears in `available_outputs` before publication.  

**Verification**  
Check that `store_expanded` is in `available_outputs` after `expand_store` is applied.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- A single example cannot confirm this rule applies universally; other workflows may require additional steps.  

**Output**  
Provides `store_expanded`, satisfying the deliverable without intermediate expansions like `expand_account` or `expand_period`.
