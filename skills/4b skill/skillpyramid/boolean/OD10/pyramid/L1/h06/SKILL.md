---
name: OD-od10-h06
description: |
  **Skill:**
---

**Skill:**  
If the three conditions (each using two distinct facts with AND logic) are all false, the default "No promotion" applies.  

**Observations:**  
- In the example, the three conditions were:  
  1. `(a and d)` → false (a is false).  
  2. `(b and e)` → false (e is false).  
  3. `(c and f)` → false (f is false).  
- All six facts (a, b, c, d, e, f) were used exactly once across the conditions.  

**Instance-Specific Guidance:**  
Check if the three conditions (each using two facts with AND) are met. If none are true, default to "No promotion".  

**Unresolved Alternative:**  
The conditions may involve OR logic or different fact pairings, which could alter the outcome. Further examples are needed to confirm the exact condition structure.

# OD-od10-h06

## Purpose
Evaluate three sequential conditions with AND logic to determine promotions, using all six facts exactly once.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: three conditions with AND logic | provides: promotion determination]
- Delegates to the sequential-condition-evaluator skill to evaluate conditions in order
- Passes the three conditions, default promotion, and six facts for processing

## Verification
- Confirm the first true condition in the sequence
- Validate that all six facts are used exactly once
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
