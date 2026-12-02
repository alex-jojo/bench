---
name: ht-ht09-h11
description: |
  Select Songting Hotel when condition a (early morning meeting) is true
---

# Hotel Selection for Condition a

## Purpose
Selects **Songting Hotel** when condition **a** (a meeting starts strictly before 09:00 on the morning after check-in) is true. This skill delegates condition evaluation to a standardized process while retaining specific mapping for condition **a**.

## When to Use
- Condition **a** is true (meeting time < 09:00 post-check-in)
- Hotel selection requires prioritization of condition **a** over other conditions

## Inputs / Expected Context
- Condition **a** status (meeting time)
- Condition **b** status (train intercity leg)
- Condition **c** status (three consecutive nights)
- Default hotel option

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions a/b/c | provides: ordered evaluation]
2. If condition **a** is true, select **Songting Hotel**
3. If condition **a** is false, let the evaluation order handle subsequent conditions

## Verification
- Confirm **Songting Hotel** is selected when meeting time < 09:00 post-check-in
- Validate condition **a** takes precedence over **b** and **c** in the sequence
- Ensure no other conditions override **a** in this specific case

## Constraints / Guardrails
- Only applies when condition **a** is true
- Relies on standardized condition evaluation order
- Does not handle condition **d** or **e** logic

## Output
- **Songting Hotel** when condition **a** is true
- Falls back to condition-evaluation-order results if **a** is false
