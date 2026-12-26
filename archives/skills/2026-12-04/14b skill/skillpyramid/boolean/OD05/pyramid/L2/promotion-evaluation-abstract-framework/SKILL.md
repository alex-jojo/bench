---
name: promotion-evaluation-abstract-framework
description: |
  **Evaluate ordered conditions (a-f) to apply the first matching promotion from a predefined hierarchy, with fallback to "No promotion" if no conditions match.**
---

# Promotion Evaluation Abstract Framework

## Purpose
Define the structured logic for determining the first applicable promotion by evaluating customer order facts (a-f) in a predefined sequence, with fallback to "No promotion" if no conditions match. This abstract skill encapsulates the common task schema of all lower-level promotion-evaluation skills.

## When to Use
When designing or analyzing promotion logic for customer orders, ensuring consistency across all promotion rules by evaluating conditions in a prioritized sequence.

## Inputs / Expected Context
- A set of six customer order facts: a (first order), b (member), c (app), d (subtotal ≥ CNY 200), e (store-brand item), f (weekend order).
- A predefined hierarchy of promotions: Double points, CNY 20 off, Free shipping, No promotion.

## Workflow
1. **Evaluate conditions in a predefined order** (specific to the store's promotion rules, not explicitly defined here).
2. **Apply the first condition that matches** the current order's facts.
3. If **no conditions match**, apply the default "No promotion."
4. Lower-level skills implement specific condition-promotion mappings within this framework.

## Verification
- Confirm that the first applicable condition is applied based on the order's facts.
- Validate that the promotion hierarchy is respected (e.g., higher-priority conditions override lower ones).

## Constraints / Guardrails
- Conditions must be evaluated **in sequence** as defined by the store's rules.
- Avoid assuming condition order unless explicitly documented.
- Default to "No promotion" only when **all conditions are false**.

## Output
- A promotion label (Double points, CNY 20 off, Free shipping, or No promotion) based on the first matching condition.
