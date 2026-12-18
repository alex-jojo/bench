---
name: dependency-r12-r03
description: |
  Expand period and publish after dictionary attachment
---

# Period Expansion and Publication  
## Purpose
Expand the period group and publish the worksheet after ensuring the account dictionary is attached.

## When to Use
When the deliverable requires `period_expanded` and the worksheet lacks `dictionary_attached`.  

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock`
- No existing `dictionary_attached` output
- No prior `period_expanded` or `published` state

## Workflow
1. [reuse skill: load-dictionary | when: dictionary not attached | provides: dictionary attachment]
2. Apply `expand_period` to generate `period_expanded`
3. Use `publish` to submit the worksheet

## Verification
Confirm `dictionary_attached` appears in `available_outputs` before `period_expanded`.  
Check publication succeeds after `period_expanded` is available.

## Constraints / Guardrails
- Requires `account_index` in `starting_stock` or `available_outputs`
- Cannot proceed without `dictionary_attached`
- Premature publication before `period_expanded` fails
- Reuse reference ensures dictionary attachment before expansion

## Output
`period_expanded` output with `dictionary_attached` prerequisite satisfied, ready for publication
