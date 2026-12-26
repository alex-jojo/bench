---
name: OD-od09-h17
description: |
  **Skill:**
---

Check if a (first order) AND b (member) are true, then delegate to [reuse skill: evaluate-promotion-conditions | when: a AND b | provides: Double points]. This skill ensures "Double points" is prioritized before other promotions.

**Instance-specific guidance:**  
Focus exclusively on verifying the a AND b condition. If true, return "Double points" directly. If false, defer to the shared promotion evaluation logic to handle d AND e → f AND c fallback sequence.

--- SKILL 2 ---
name: evaluate-promotion-conditions
description: Evaluate promotion conditions in priority order: a AND b → d AND e → f AND c, defaulting to no promotion.

# Evaluate Promotion Conditions

## Purpose
Determine the correct promotion by evaluating conditions in a predefined priority sequence.

## When to Use
When selecting a promotion based on customer order facts (a-f) according to a strict evaluation hierarchy.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
1. Check if a AND b are both true → apply "Double points"
2. If not, check if d AND e are both true → apply "Free shipping"
3. If not, check if f AND c are both true → apply "CNY 20 off"
4. If none apply, default to "No promotion"

## Verification
Confirm the evaluation follows the exact priority sequence: a AND b > d AND e > f AND c > default.

## Constraints / Guardrails
- Must evaluate conditions strictly in the specified order
- Cannot consider alternative condition combinations
- Default is only used when all three conditions fail

## Output
The first matching promotion from the sequence: "Double points", "Free shipping", "CNY 20 off", or "No promotion"
