---
name: od-od12-h06
description: |
  Determines promotion based on condition evaluation, reusing shared logic for "CNY 20 off" eligibility.
---

# Promotion Decision for Order H06

## Purpose
Evaluate promotion eligibility by reusing shared condition logic for "CNY 20 off" and resolving feedback conflicts.

## When to Use
When determining promotion for an order with feedback ruling out "CNY 20 off" and conditions a (first order), c (app), and d (subtotal ≥ 200) met.

## Inputs / Expected Context
- Order attributes: first order (a), app placement (c), subtotal ≥ 200 (d)
- Feedback confirming "CNY 20 off" is incorrect

## Workflow
1. Reuse shared condition evaluation logic for "CNY 20 off" promotion:
   [reuse skill: condition-evaluation-cny20off | when: b, c, d | provides: promotion eligibility]
2. If "CNY 20 off" is ruled out, determine the correct promotion from remaining options:
   - If condition **a** (first order) is first true, apply "Free shipping"
   - If condition **c** (app) is first true, apply "Double points"
3. Output the confirmed promotion label based on condition priority.

## Verification
Confirm promotion is either "Free shipping" or "Double points" when "CNY 20 off" is ruled out. Validate condition priority logic aligns with feedback.

## Constraints / Guardrails
- Only evaluates conditions a, c, d when "CNY 20 off" is explicitly ruled out
- Relies on shared skill for core condition prioritization (b > c > d)
- Preserves feedback handling for incorrect promotion labels

## Output
Promotion label: "Free shipping" if **a** is first true, "Double points" if **c** is first true
