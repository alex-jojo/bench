---
name: OD-od03-h19
description: |
  Determines promotion based on sequential condition checks using a reusable evaluation framework.
---

# OD-od03-h19: Free Shipping Promotion Logic

## Purpose  
Applies "Free shipping" promotion when specific order conditions are met, leveraging a reusable condition evaluation framework.

## When to Use  
- Orders placed through the app (c) with store-brand items (e).  
- Situations requiring sequential condition checks with a default fallback.  

## Inputs / Expected Context  
- A predefined condition hierarchy (a-f).  
- The condition-evaluation-framework for sequential rule checking.  

## Workflow  
1. [reuse skill: condition-evaluation-framework | when: conditions checked in order | provides: promotion decision]  
2. The framework evaluates conditions a-f sequentially.  
3. If conditions c (app placement) and e (store-brand item) are both true, "Free shipping" is applied.  
4. Other conditions (d, f, a/b) are only evaluated if prior conditions fail.  

## Verification  
- Confirm the condition order prioritizes c and e first.  
- Validate "Free shipping" is applied only when both c and e are true.  

## Constraints / Guardrails  
- Framework must check conditions in the exact order a-f.  
- No conflicting rules within the same hierarchy.  
- Default "No promotion" applies only when all conditions fail.  

## Output  
"Free shipping" if conditions c and e are met; otherwise, result from the condition-evaluation-framework.
