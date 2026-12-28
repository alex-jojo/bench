---
name: HT-ht03-h16
description: |
  Selects the Hechuan Hotel when the lead guest's first meeting after check-in starts at 08:59 (condition a is true), with delegation to the train-arrival-songting-selection skill for train arrival scenarios.
---

# HT-ht03-h16: Hechuan Hotel Selection for 08:59 Meeting

## Purpose
Selects the Hechuan Hotel when the lead guest's first meeting after check-in starts at 08:59 (condition a is true), with delegation to the train-arrival-songting-selection skill for train arrival scenarios.

## When to Use
- When the lead guest's first meeting after check-in starts at 08:59 (condition a is true).
- When condition b (train arrival) is also true, delegates to the train-arrival-songting-selection skill.

## Inputs / Expected Context
- Condition a (meeting at 08:59) is true.
- Condition b (train arrival) may be true or false.
- Other conditions (c, d, e, f) are evaluated if relevant.

## Workflow
1. Check if condition a (meeting at 08:59) is true.
2. If true, delegate to [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition].
3. If condition b is also true, the train-arrival-songting-selection skill takes precedence.
4. If condition a is true and condition b is false, select Hechuan Hotel as per the original logic.

## Verification
- Confirm condition a is true and is the first true condition.
- Ensure the train-arrival-songting-selection skill is used when condition b is true.
- Validate that the hotel selection aligns with the first true condition in the example.

## Constraints / Guardrails
- Only applies when condition a is true and is the first true condition.
- Delegates to train-arrival-songting-selection when condition b is also true.
- Does not override other conditions if they are also true but not evaluated first.

## Output
- Hechuan Hotel when condition a is true and condition b is false.
- Hotel selection based on train-arrival-songting-selection when condition b is true and is the first true condition.
