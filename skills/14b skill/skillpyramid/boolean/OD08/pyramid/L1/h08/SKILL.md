---
name: od-od08-h08
description: |
  **Skill for Instance H08 with condition evaluation delegation**
---

# Evaluate Weekend/High-Subtotal Promotion for H08

## Purpose
Determine the correct promotion for orders with weekend placement and high subtotal, delegating core evaluation logic to a shared skill.

## When to Use
When processing orders where:
- `b` (Member) is true
- `d` (subtotal ≥ CNY200) is true
- `f` (weekend order) is true
And feedback indicates "CNY 20 off" was incorrectly applied.

## Inputs / Expected Context
- Boolean facts: a, b, c, d, e, f
- Three ordered conditions with promotion labels
- Default promotion label ("No promotion")

## Workflow
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating promotion conditions | provides: promotion label]
   - Pass the six facts (a-f), three ordered conditions, and default promotion
   - Conditions must use unique fact combinations (no overlaps)
2. For this instance, prioritize checking:
   - Condition 1: `f AND d` → "Free shipping"
   - Condition 2: `b AND d` → "CNY 20 off"
   - Condition 3: `c AND e` → "Double points"
3. Apply the first true condition's promotion, defaulting to "No promotion" if all fail

## Verification
Confirm the promotion matches the first true condition (e.g., "Free shipping" for `f AND d`), ensuring:
- All six facts are used exactly once across conditions
- "CNY 20 off" is ruled out when `f AND d` is true

## Constraints / Guardrails
- Conditions must use non-overlapping facts (a-f)
- Order of conditions determines priority (earlier conditions override later ones)
- Feedback confirms "CNY 20 off" is invalid when `f AND d` is true

## Output
Applied promotion label ("Free shipping", "CNY 20 off", "Double points", or "No promotion")
