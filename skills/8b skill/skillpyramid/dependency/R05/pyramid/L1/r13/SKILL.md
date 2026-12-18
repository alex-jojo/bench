---
name: dependency-r05-r13
description: |
  Ensure store expansion prerequisites by loading dictionary and verifying period expansion
---

# Store Expansion Prerequisites  
## Purpose
Guarantee store expansion prerequisites are met by loading the account dictionary and confirming period expansion before expanding the store group.

## When to Use
When the worksheet requires `store_expanded` but lacks `dictionary_attached` or `period_expanded`. This skill ensures mandatory prerequisites are fulfilled before store expansion.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `period_expanded` (optional, if already expanded)

## Workflow
1. [reuse skill: load-dictionary | when: dictionary_missing | provides: dictionary_attached]
2. Verify `dictionary_attached` via `inspect`
3. Check for `period_expanded` via `inspect`
4. If prerequisites met, proceed to `expand_store`; otherwise, void candidate

## Verification
Confirm `dictionary_attached` and `period_expanded` appear in `available_outputs` after prerequisite operations. Failure to meet these conditions voids the candidate.

## Constraints / Guardrails
- Single-use operation: Cannot be reapplied if already performed
- Mandatory prerequisite: `load-dictionary` must succeed before `expand_store`
- Legal ordering: `load-dictionary` and `period_expanded` must precede `expand_store`
- Work unit cost: Each prerequisite check consumes 1 work unit

## Output
`store_expanded` - Expanded store group enabled through prerequisite fulfillment
