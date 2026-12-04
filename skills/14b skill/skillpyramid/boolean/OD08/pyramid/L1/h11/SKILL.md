---
name: od-od08-h11
description: |
  **Skill:**
---

Applies "Double points" promotion if customer's first order (a) and subtotal ≥ CNY200 (d) are both true, delegating condition evaluation to shared logic.

**Observations:**  
- Trajectory H11 confirms a, d, e, f are all true.  
- "Free shipping" was incorrectly applied due to misordering of condition evaluation.  

**Unresolved Alternatives:**  
- Ambiguity remains in exact condition-label mappings for "CNY 20 off" and "Free shipping".  

# Evaluate Conditions for Double Points Promotion  

## Purpose  
Apply "Double points" promotion when customer's first order and subtotal ≥ CNY200, delegating ordered condition evaluation to a shared evaluation framework.  

## When to Use  
When determining promotions for orders where the first condition (a AND d) takes precedence over other combinations.  

## Inputs / Expected Context  
- Boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)  
- Three ordered conditions:  
  1. (a AND d) → "Double points"  
  2. (e AND f) → "Free shipping"  
  3. (b AND c) → "CNY 20 off"  
- Default promotion: "No promotion"  

## Workflow  
1. Define three conditions with exact fact usage:  
   - Condition 1: (a AND d) → "Double points"  
   - Condition 2: (e AND f) → "Free shipping"  
   - Condition 3: (b AND c) → "CNY 20 off"  
2. [reuse skill: evaluate-conditions-and-apply-promotion | when: ordered condition evaluation | provides: promotion label]  
3. Use the shared skill to apply the first true condition or default.  

## Verification  
Confirm "Double points" is applied when a AND d are true, even if e AND f are also true. Validate that all six facts are used exactly once across conditions.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict order; earlier conditions override later ones.  
- Each fact (a-f) must appear exactly once across all conditions.  

## Output  
Promotion label: "Double points", "Free shipping", "CNY 20 off", or "No promotion".
