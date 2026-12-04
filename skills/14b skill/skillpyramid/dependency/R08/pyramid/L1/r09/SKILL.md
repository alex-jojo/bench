---
name: dependency-r08-r09
description: |
  Provisional Skill: Account Index Handoff Workflow with Dictionary Prerequisite
---

# Account Index Handoff Workflow with Dictionary Prerequisite

## Purpose  
Generate the `account_index` output by expanding the store group to expose `source_rows`, then applying `index_accounts`, with a prerequisite check for `dictionary_attached` via reuse reference.

## When to Use  
When the deliverable requires `account_index` and `dictionary_attached` is not already present in `starting_stock` or `available_outputs`.

## Inputs / Expected Context  
- A worksheet state where `source_rows` are not in `starting_stock` but `dictionary_attached` may be missing.  
- No prior expansion of account/period/store groups (expansions are irrelevant to dictionary attachment).  

## Workflow  
1. [reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
2. **Expand the store group** (`expand_store`) to expose `source_rows`.  
3. **Apply `index_accounts`** to produce the required `account_index` for publication.  
4. **Publish** the worksheet when `account_index` is available.  

## Verification  
Confirm both `dictionary_attached` (via reuse reference) and `account_index` are present in the worksheet before publication.  

## Constraints / Guardrails  
- `load_dictionary` must be executed (via reuse reference) before `index_accounts` to ensure `dictionary_attached` is available.  
- Expanding groups (store, account, period) is irrelevant to dictionary attachment but required to expose `source_rows`.  
- No evidence supports prerequisites for `load_dictionary` (e.g., `index_accounts` or prior expansions).  

## Output  
The worksheet with `account_index` produced via `index_accounts`, preceded by `dictionary_attached` via reuse reference, ready for publication.
