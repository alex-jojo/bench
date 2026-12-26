---
name: OD-od11-h08
description: |
  Apply "Free shipping" promotion when conditions a, c, and d are true via shared promotion evaluation logic.
---

# Free Shipping Promotion Application

## Purpose  
Apply the "Free shipping" promotion when the shared promotion-condition-evaluation determines that conditions a (first order), c (app placement), and d (subtotal ≥ CNY 200) are the first applicable combination in the predefined priority sequence.

## When to Use  
When the customer's order meets the criteria for "Free shipping" (a, c, d) and the shared promotion evaluation logic must determine promotion eligibility.

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order).  
- Reuse of `promotion-condition-evaluation` to determine the first applicable promotion based on predefined condition order.

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion eligibility | provides: first applicable promotion label]  

## Verification  
Ensure the shared promotion-condition-evaluation returns "Free shipping" when a, c, and d are true and no higher-priority conditions (e.g., e) are met.

## Constraints / Guardrails  
- The shared promotion-condition-evaluation must prioritize "Free shipping" (a + c + d) only if no higher-priority conditions are true.  
- Avoid hardcoding promotion logic; rely entirely on the shared `promotion-condition-evaluation` skill.

## Output  
The "Free shipping" promotion label when the shared promotion-condition-evaluation identifies a, c, and d as the first applicable condition combination.
