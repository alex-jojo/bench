---
name: od-od08-h01
description: |
  **Skill for Instance H01** with shared promotion evaluation logic
---

# Skill for Instance H01

## Purpose  
Apply "CNY 20 off" when the order is placed via the app **AND** includes a store-brand item, using shared condition evaluation logic.

## When to Use  
When the order is placed via the app (c) and includes a store-brand item (e), and no higher-priority conditions apply.

## Inputs / Expected Context  
- Boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)  
- Three ordered conditions (each using 1-3 facts)  
- Default promotion label ("No promotion")

## Workflow  
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: condition evaluation needed | provides: promotion label]  
   - Pass the three ordered conditions:  
     - Condition 1: c AND e  
     - Condition 2: (b AND d) OR f  
     - Condition 3: a AND d  
   - Default promotion: "No promotion"  
2. Return the promotion label determined by the shared evaluation logic.

## Verification  
Confirm that "CNY 20 off" is applied when c and e are true, and no higher-priority conditions override it.

## Constraints / Guardrails  
- The six facts (a-f) must be used exactly once across all conditions.  
- Condition order determines priority (earlier conditions override later ones).  

## Output  
Promotion label ("CNY 20 off" if condition 1 is true, or another label based on evaluation).
