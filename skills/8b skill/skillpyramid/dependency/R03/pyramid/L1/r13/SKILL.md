---
name: dependency-r03-r13
description: |
  Ensure period expansion prerequisites by reusing account expansion
---

# Provisional Skill: Period Expansion Prerequisites with Account Expansion Reuse

## Purpose
Ensure period expansion can proceed by first exposing account-level data through the `expand-account` operation.

## When to Use
Use this operation when the worksheet requires period expansion (`expand_period`) but lacks the `account_expanded` output.  
[reuse skill: expand-account | when: expand_period is needed | provides: account_expanded]

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.  
- The `account_expanded` output must not already be present in `available_outputs`.  

## Workflow
1. [reuse skill: expand-account | when: expand_period is needed | provides: account_expanded]  
2. Apply `expand_period` after confirming `account_expanded` is available.  
3. Verify that `period_expanded` is now available in `available_outputs`.  

## Verification
Check that `account_expanded` is present in `available_outputs` before attempting `expand_period`.  

## Constraints / Guardrails
- This operation is single-use. Applying `expand_period` without `account_expanded` voids the candidate.  
- Ensure `account_expanded` is not already present before invoking this step.  
- Dependencies on `map_lines` or `index_accounts` are not guaranteed and require separate validation.

## Output
The `period_expanded` output, which exposes the period group for further processing.
