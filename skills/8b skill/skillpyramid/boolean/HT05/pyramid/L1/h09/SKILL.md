---
name: HT-ht05-h09
description: |
  Evaluates hotel selection conditions with prioritization of train arrival and group size when applicable, reusing the condition-evaluation-process.
---

# Hotel Selection with Condition Prioritization

## Purpose
Selects the correct hotel by reusing the condition-evaluation-process to evaluate conditions a-f in sequence, then applying overrides for train arrival (b) and group size (f) when condition a is false.

## When to Use
When selecting a hotel for a business trip where train arrival (b) and group size (f) are critical factors, especially when condition a (early meeting) is false.

## Inputs / Expected Context
- Conditions a (meeting before 09:00), b (train arrival), c (three consecutive nights), d (arrival after 22:00), e (first visit), f (group size ≥2)
- A default hotel option for when all conditions are false
- Feedback about incorrect hotel selections (e.g., "Qinglan Hotel" being invalid)

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: first true condition's hotel]
2. If feedback confirms "Qinglan Hotel" is invalid and condition **a** is true, override the selection with the next applicable condition.
3. If conditions **b** (train arrival) or **f** (group size ≥2) are true and **a** is false, prioritize their mapped hotels over other conditions.
4. If all conditions are false, use the default hotel.

## Verification
Confirm that the hotel selection respects the priority of **b** and **f** when **a** is false, and correctly overrides "Qinglan Hotel" based on feedback.

## Constraints / Guardrails
- Always follow the condition-evaluation-process order (a → b → c → d → e → f)
- "Qinglan Hotel" is invalid if condition **a** is true and feedback confirms this
- Group size (f) and train arrival (b) take precedence over other conditions when **a** is false

## Output
The selected hotel based on condition evaluation, with overrides for "Qinglan Hotel" when condition **a** is true and feedback confirms invalidity.
