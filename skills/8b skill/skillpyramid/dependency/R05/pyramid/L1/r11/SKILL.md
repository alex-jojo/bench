---
name: dependency-r05-r11
description: |
  Ensure dictionary attachment before period expansion prerequisites
---

# Dependency R05 R11: Period Expansion Prerequisites  
**Supported Rule**: Period expansion requires explicit dictionary attachment as a prerequisite.  

## Purpose
Ensure the account dictionary is attached before attempting period group expansion to prevent candidate voiding.  

## When to Use
When expanding a period group (`expand_period`) and the worksheet lacks `dictionary_attached`. This rule applies when `expand_period` fails with `candidate_void` due to missing dictionary linkage.  

## Inputs / Expected Context
- `base_worksheet` from starting_stock  
- `account_index` from starting_stock (if required by tool constraints)  
- `dictionary_attached` must be available for period expansion  

## Workflow
[reuse skill: load-dictionary | when: period expansion required | provides: dictionary attachment]  
1. Call `inspect` to confirm `dictionary_attached` is in `available_outputs`  
2. Proceed to `expand_period` only if `dictionary_attached` is verified  
3. If `expand_period` fails, re-evaluate prerequisites (e.g., unexpanded store/account groups)  

## Verification
Confirm `dictionary_attached` appears in `available_outputs` before attempting `expand_period`. Failure to produce this output voids the candidate.  

## Constraints / Guardrails
- Mandatory prerequisite: `load-dictionary` must succeed before `expand_period`  
- Single-use: Cannot reapply `load-dictionary` if already performed  
- Tool-specific: `expand_period` requires `dictionary_attached` to avoid `candidate_void`  

## Output
`period_expanded` - Expanded period group enabled through prerequisite dictionary attachment
