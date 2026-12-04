---
name: dependency-r08-r03
description: |
  Expand Store Group for Store Key Materialization with Dictionary Prerequisite
---

# Expand Store Group for Store Key Materialization with Dictionary Prerequisite

## Purpose  
Materialize the store key on the worksheet via `expand_store` to achieve `store_expanded`, ensuring `dictionary_attached` is available as a prerequisite for any subsequent mapping/indexing operations.

## When to Use  
When the deliverable requires `store_expanded` and the worksheet lacks `dictionary_attached`, which is critical for operations like `map_lines` or `index_accounts` that may follow this step.

## Inputs / Expected Context  
- A worksheet state where `store_expanded` is missing.  
- `dictionary_attached` may be absent (requires explicit attachment via `load_dictionary`).  
- No prior expansion of account/period/store groups (expansions are irrelevant to dictionary attachment).

## Workflow  
1. **Inspect** the worksheet to confirm `store_expanded` is missing.  
2. **[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]**  
3. **Execute `expand_store`** immediately to produce `store_expanded`.  
4. **Avoid using `expand_account`, `expand_period`, or `expand_store`** for unrelated group expansions.  

## Verification  
Confirm `store_expanded` is present in the worksheet after executing `expand_store`, and `dictionary_attached` is available via the reuse reference.  

## Constraints / Guardrails  
- `expand_store` is the only tool that produces `store_expanded` (no alternative paths).  
- Dictionary attachment (`dictionary_attached`) is required as a prerequisite for subsequent mapping/indexing operations, even if not directly used here.  
- No evidence supports prerequisites for `expand_store` (e.g., `index_accounts` or prior expansions).  

## Output  
The worksheet with `store_expanded` materialized via `expand_store`, and `dictionary_attached` ensured via `load_dictionary` for downstream operations.
