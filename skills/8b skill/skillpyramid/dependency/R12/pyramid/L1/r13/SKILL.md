---
name: dependency-r12-r13
description: |
  Ensure dictionary attachment before period expansion prerequisites
---

# Provisional Skill: Period Expansion Prerequisites  
**Supported Rule**: Expanding the period group (`expand_period`) requires prior completion of `load_dictionary` to establish data linkage.  

## When to Use  
When `period_expanded` is needed but `expand_period` fails without first attaching the account dictionary via `[reuse skill: load-dictionary | when: dictionary missing | provides: dictionary attachment]`.  

## Inputs / Expected Context  
- Base worksheet with `account_index` and `starting_stock`.  
- No existing `dictionary_attached` output.  

## Workflow  
1. [reuse skill: load-dictionary | when: dictionary missing | provides: dictionary attachment]  
2. Verify `dictionary_attached` exists via `inspect`.  
3. Proceed to `expand_period` only after dictionary is confirmed attached.  

## Verification  
Check `dictionary_attached` appears in `available_outputs` before attempting `expand_period`.  

## Constraints / Guardrails  
- Requires `load-dictionary` to be completed first.  
- Cannot proceed if `dictionary_attached` already exists.  
- Failure to meet prerequisites voids the candidate irreversibly.  

**Note**: A single failure does not confirm a universal rule. Future instances must test whether prerequisite operations resolve the issue.
