---
name: dependency-r05-r02
description: |
  Ensure dictionary linkage before period expansion for downstream processing
---

# Period Expansion Requirement with Dictionary Prerequisite

## Purpose
Guarantee `dictionary_attached` is available via `load_dictionary` before attempting period expansion, enabling downstream processing requirements.

## When to Use
When the worksheet requires `period_expanded` and `dictionary_attached` is not already present in `available_outputs`.

## Inputs / Expected Context
- `base_worksheet` from starting_stock  
- `dictionary_attached` (produced by `load_dictionary`)  
- `period_expanded` (optional, if already available)  

## Workflow
1. [reuse skill: load-dictionary | when: dictionary_attached missing | provides: dictionary linkage]  
2. If `period_expanded` is missing from `available_outputs`:  
   - Call `expand_period` to produce `period_expanded`  
3. Proceed to subsequent operations requiring period key materialization  

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after `load_dictionary` execution. Verify `period_expanded` is present if required.  

## Constraints / Guardrails
- Mandatory prerequisite: `load_dictionary` must precede `expand_period`  
- Single-use: Cannot reapply `load_dictionary` if already performed  
- Tool-specific: Only produces `period_expanded` if explicitly called  

## Output
`period_expanded` - Period key materialized for downstream processing, contingent on `dictionary_attached` being available
