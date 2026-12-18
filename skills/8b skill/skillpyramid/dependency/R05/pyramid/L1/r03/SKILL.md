---
name: dependency-r05-r03
description: |
  Expand store group directly after ensuring dictionary attachment
---

### Store Expansion with Dictionary Prerequisite  
**Supported Rule**: When the required output is `store_expanded` and the base worksheet is available, expanding the store directly via `expand_store` is sufficient to satisfy the deliverable, enabling publication without additional steps. This workflow now requires attaching the account dictionary first to meet shared prerequisites.  
**Applicability**: Valid in cases where the target output is explicitly `store_expanded` and no intermediate processing (e.g., mapping, indexing, or aggregation) is required.  

## Purpose
Expand the store group directly to produce `store_expanded`, ensuring dictionary attachment is completed first to satisfy shared prerequisites.

## When to Use
When the worksheet requires `store_expanded` as the target output and no intermediate processing is needed. This skill assumes the account dictionary is already attached via `load_dictionary`.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `dictionary_attached` from prior operation (e.g., `load_dictionary`)

## Workflow
1. [reuse skill: load-dictionary | when: dictionary_attached is needed | provides: dictionary attachment]
2. Call `inspect` to confirm `dictionary_attached` is in `available_outputs`
3. If `store_expanded` is not available, call `expand_store` to produce it
4. Call `inspect` to confirm `store_expanded` is in `available_outputs`
5. Proceed to publication

## Verification
Confirm `dictionary_attached` and `store_expanded` appear in `available_outputs` after required operations. Failure to produce these outputs voids the candidate.

## Constraints / Guardrails
- Single-use operation: Cannot be reapplied if already performed
- Mandatory prerequisite: Requires `dictionary_attached` before `expand_store`
- Tool-specific: Only produces `store_expanded`; no other outputs

## Output
`store_expanded` - Expanded store group enabling direct publication when no intermediate processing is required
