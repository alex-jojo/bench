---
name: promotion-condition-evaluation-framework
description: |
  Hierarchical promotion assignment system using six structured facts (a-f) with three prioritized conditions and a default fallback
---

# Promotion Condition Evaluation Framework

## Purpose
Evaluate ordered conditions (a-f) in sequence to determine the first applicable promotion, using a default if no conditions match. This framework abstracts the common schema across all instance-specific promotion evaluation skills.

## When to Use
When determining the correct promotion for a customer order based on structured fact combinations (a-f) with explicit condition prioritization.

## Inputs / Expected Context
- Six binary facts:
  - `a`: First order (zero prior completed orders)
  - `b`: Membership status is "Member"
  - `c`: Order placed through the app
  - `d`: Merchandise subtotal ≥ CNY 200
  - `e`: Order includes a store-brand item
  - `f`: Order placed on Saturday or Sunday
- Three ordered conditions (each composed of one or more facts)
- Default promotion ("No promotion")

## Workflow
1. **Condition Prioritization**: Evaluate conditions in a predefined sequence (e.g., Condition 1 → Condition 2 → Condition 3)
2. **Fact Evaluation**: For each condition, check if its required facts are true
3. **Promotion Assignment**: Apply the first condition that evaluates to true
4. **Default Fallback**: If all conditions are false, apply the default "No promotion"

## Verification
- Confirm the promotion matches the first true condition in the ordered sequence
- Ensure no higher-priority condition was untested or misordered
- Validate that all six facts (a-f) are used exactly once across conditions

## Constraints / Guardrails
- Each of the six facts (a-f) must be used exactly once across the three conditions
- Conditions must be evaluated in the specified order; later conditions cannot override earlier matches
- Default promotion applies only when all three conditions are explicitly false
- Promotion labels must be one of: "Double points", "CNY 20 off", "Free shipping", or "No promotion"

## Output
- One of four promotions: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
- The evaluation process explicitly follows the prioritized condition sequence with fact-based triggers
