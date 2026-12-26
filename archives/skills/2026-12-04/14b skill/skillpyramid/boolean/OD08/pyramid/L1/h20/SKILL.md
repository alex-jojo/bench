---
name: od-od08-h20
description: |
  **Skill for Instance H20** with delegated condition evaluation
---

# Skill for Instance H20

## Purpose  
Apply "Double points" promotion when the customer is a Member (b) and has no prior completed orders (a), using shared condition evaluation logic.

## When to Use  
When determining the promotion for a first-order Member (a and b true) with unmet conditions for other promotions (e.g., no app usage, subtotal < CNY200).

## Inputs / Expected Context  
- Boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)  
- Three ordered conditions:  
  1. c AND d → "CNY 20 off"  
  2. e OR f → "Free shipping"  
  3. a AND b → "Double points"  
- Default promotion: "No promotion"

## Workflow  
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating ordered conditions | provides: promotion label]  
   - Pass the six facts (a-f), three conditions, and default to the shared skill.  
   - The shared skill evaluates conditions in order and returns the first true promotion or default.  

## Verification  
Confirm that "Double points" is applied when a and b are true, and other conditions (e.g., c AND d, e OR f) are false. Ensure all six facts are used exactly once across conditions.

## Constraints / Guardrails  
- Conditions must use unique facts (no overlaps).  
- Order of conditions determines priority.  
- Default applies only if all conditions are false.

## Output  
The applied promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion").
