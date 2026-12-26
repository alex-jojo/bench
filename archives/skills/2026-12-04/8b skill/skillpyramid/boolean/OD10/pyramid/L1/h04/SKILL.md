---
name: od-od10-h04
description: |
  Apply promotion selection using sequential condition evaluation for instance H04
---

# Skill Induction for Instance H04

## Purpose
Determine the applicable promotion by evaluating ordered conditions using a shared sequential evaluation process.

## When to Use
When selecting a promotion based on a set of ordered conditions and a default fallback for instance H04.

## Inputs / Expected Context
- Conditions:  
  1. `a AND c` (first order and app placement)  
  2. `e` (store-brand item)  
  3. `f` (Saturday/Sunday)  
- Default promotion: **No promotion**
- Facts:  
  - `a` = true  
  - `c` = true  
  - `e` = true  
  - `d` = false  
  - `f` = false  

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: evaluating promotion conditions | provides: first-true-condition-promotion]  
1. Trigger the shared condition evaluation process with the three ordered conditions and default.  
2. Confirm **Double points** is applied due to the first true condition (`a AND c`).  
3. Validate feedback rules out other labels like **CNY 20 off**.  

## Verification
- Confirm **Double points** is applied when `a AND c` is true.  
- Validate **CNY 20 off** is ruled out due to subtotal <200.  

## Constraints / Guardrails
- Conditions must be explicitly ordered as: `a AND c` → `e` → `f`.  
- Default (**No promotion**) only applies if all conditions are false.  

## Output
The promotion label determined by the first true condition or the default
