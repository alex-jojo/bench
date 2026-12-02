---
name: od-od10-h10
description: |
  Promotional evaluation for instance H10 with condition-based logic
---

# Promotional Evaluation for Instance H10

## Purpose
Determine the applicable promotion using specific condition combinations and a default fallback by reusing the sequential condition evaluation framework.

## When to Use
When evaluating promotions based on ordered conditions involving membership status, store-brand items, order placement day, and other contextual factors.

## Inputs / Expected Context
- Condition 1: (b AND d) - Member and subtotal ≥ CNY 200
- Condition 2: (e AND c) - Store-brand item and app order
- Condition 3: (f AND a) - Weekend order and first-time customer
- Default: "No promotion" if all conditions fail

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions are ordered | provides: sequential evaluation]
   - Pass conditions: [(b AND d), (e AND c), (f AND a)]
   - Pass default: "No promotion"
2. Return the promotion label from the shared skill's evaluation

## Verification
- Confirm "No promotion" is applied when b, e, f are true but d, a, c are false
- Validate condition order prioritization through test cases

## Constraints / Guardrails
- Conditions must follow the exact order: 1 → 2 → 3
- Default is only used when all conditions are explicitly false
- Cannot override condition logic from the shared skill

## Output
The promotion label determined by the first true condition or the default
