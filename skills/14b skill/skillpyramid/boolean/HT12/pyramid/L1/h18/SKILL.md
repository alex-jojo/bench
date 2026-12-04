---
name: HT-ht12-h18
description: |
  **Skill for Instance H18** with centralized condition evaluation
---

# Skill for Instance H18

## Purpose
Delegate hotel selection evaluation to a shared logic module, using instance-specific condition-to-hotel mappings for H18.

## When to Use
When processing business trip itineraries for instance H18, after gathering condition values (a-f) and instance-specific hotel mappings.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Instance-specific condition-to-hotel mappings for H18 (e.g., a→[Songting/Yunbo/Qinglan])
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: evaluating H18 conditions | provides: hotel selection based on condition mappings]
2. Input the six boolean conditions (a-f) and H18's condition-to-hotel mappings to the shared evaluation skill
3. The shared skill returns the hotel label based on the first true condition or default

## Verification
Confirm the shared skill is invoked with correct condition values and H18-specific mappings. Validate the output matches the expected hotel for condition a (excluding Hechuan Hotel based on feedback).

## Constraints / Guardrails
- Assumes H18's condition-to-hotel mappings are defined separately
- Does not handle actual hotel booking or travel validation
- Requires explicit condition evaluation order (a→b→c→d→e→f)
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the shared evaluation logic, with Hechuan Hotel explicitly excluded for condition a based on feedback.
