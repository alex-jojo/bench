---
name: ht-ht09-h02
description: |
  Selects Songting Hotel when condition a is true, leveraging shared condition evaluation logic
---

# Hotel Selection for Condition a

## Purpose
Chooses Songting Hotel when condition a is met, leveraging shared condition evaluation logic

## When to Use
- Condition a (meeting starts strictly before 09:00 on the day after check-in) is true
- Standardized condition evaluation is required

## Inputs / Expected Context
- Condition a status (meeting time)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option

## Workflow
[reuse skill: condition-evaluation-order | when: conditions need ordered evaluation | provides: a→b→c prioritization]
1. Evaluate conditions using shared prioritization (a → b → c)
2. If condition a is true, select Songting Hotel
3. If condition a is false, follow shared logic for subsequent conditions

## Verification
- Confirm condition a triggers Songting Hotel selection
- Validate shared evaluation order is maintained
- Ensure no condition override occurs outside defined sequence

## Constraints / Guardrails
- Must be used with condition-evaluation-order for proper prioritization
- Condition a mapping is exclusive to this skill
- Evaluation order cannot be modified without revalidation

## Output
- Songting Hotel when condition a is true
