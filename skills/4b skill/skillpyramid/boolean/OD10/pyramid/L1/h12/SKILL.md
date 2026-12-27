---
name: OD-od10-h12
description: |
  **Skill:**
---

**Skill:**  
Use the sequential-condition-evaluator to determine promotions based on three conditions with AND logic, ensuring all six facts are used exactly once.

**Observations:**  
- The order is a first order (a = true) and the customer is a member (b = true).  
- The first condition (a and b) is true, so "Double points" is applied.  
- The user submitted "No promotion", which is incorrect.  

**Unresolved Alternatives:**  
- If the first condition were only "a" or "b" alone, the promotion might differ.  
- The default "No promotion" is invalid here, but the conditions must have been structured to prioritize a and b.  

**Instance-Specific Guidance:**  
- For first-order members, "Double points" is the correct promotion.  
- Verify that the conditions explicitly include "a and b" as a valid rule.

# OD-od10-h12

## Purpose
A skill that delegates promotion determination to the sequential-condition-evaluator, ensuring all six facts are used exactly once across three conditions.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: a and b | provides: promotion decision]
1. The sequential-condition-evaluator evaluates conditions in order, using all six facts exactly once.
2. If the first condition (a and b) is true, "Double points" is applied.
3. If all conditions are false, the default promotion ("No promotion") is applied.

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
