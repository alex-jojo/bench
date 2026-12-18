---
name: OD-od12-h04
description: |
  Apply "CNY 20 off" promotion for new members using sequential condition evaluation with reused shared logic.
---

# Apply CNY 20 off Promotion for New Members

## Purpose
Trigger the "CNY 20 off" promotion when a customer has no prior orders and is a member, using sequential condition evaluation.

## When to Use
When evaluating promotions for customers with no prior orders (a) and membership status (b), prioritizing these conditions over others.

## Inputs / Expected Context
- Customer order data containing facts a (first order), b (member), d (subtotal ≥200), and other relevant conditions.
- A predefined order of condition evaluation (a → b → c → d → e → f).

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: conditions a-f are evaluated in order | provides: first true condition result]
2. If the first true condition is a AND b, apply "CNY 20 off".
3. If no conditions are met, default to "No promotion".

## Verification
Confirm "CNY 20 off" is applied when a and b are true, and other conditions do not override this priority.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order using the Condition-Evaluation-In-Order skill.
- The promotion is only applicable when a and b are both true.
- Overrides by other conditions are explicitly excluded in this logic.

## Output
The promotion label "CNY 20 off" if a and b are true, otherwise "No promotion".
