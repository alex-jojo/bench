---
name: ht-ht08-h17
description: |
  Selects hotel based on condition evaluation order with reuse of condition-a logic
---

# HT-ht08-h17 Hotel Selector

## Purpose
Determines the correct hotel by evaluating conditions in sequence, reusing condition-a logic when applicable.

## When to Use
- When conditions `a`, `b`, and `c` need evaluation in sequence
- When train arrival (`b`) is true but feedback indicates alternative hotels

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation of condition truth values (e.g., `b` = true, `a` = false)
- Access to default hotel selection logic

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
   - [reuse skill: condition-a-hotel-selector | when: a is true | provides: a-condition hotel selection]
2. If `a` is false, evaluate condition `b` (train arrival)
   - If `b` is true, prioritize hotels mapped to `b` (Hechuan, Yunbo)
3. If `b` is false, evaluate condition `c` (three consecutive nights)
4. If all conditions are false, use default hotel (Hechuan)

## Verification
- Confirm hotel selection aligns with first true condition in evaluation order
- Validate reuse of condition-a logic when applicable
- Ensure default hotel is used only when all conditions fail

## Constraints / Guardrails
- Must respect evaluation order (`a → b → c`) for condition prioritization
- Cannot override condition-a logic when it is the first true condition
- Default hotel (Hechuan) is only used when all conditions are false
- Maintains atomicity by delegating condition-a logic to the shared skill

## Output
- Hotel selection based on first true condition in evaluation sequence
