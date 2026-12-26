---
name: HT-ht02-h13
description: |
  Select Songting Hotel when the first true condition is a (meeting before 09:00) by reusing a dedicated capability.
---

# HT-ht02-h13: Hotel Selection for Meeting Before 09:00

## Purpose
Delegate hotel selection to a specialized skill when condition a (meeting before 09:00) is the first valid condition.

## When to Use
- When condition a is true and is evaluated first in the condition hierarchy.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Other conditions (b, c, d, e, f) are either false or not evaluated first.

## Workflow
1. Evaluate conditions in order (a → b → c → d → e → f).
2. If condition a is true, [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel selection].
3. If a is false, delegate to subsequent conditions or default.

## Verification
- Confirm meeting time is strictly before 09:00 on the day after check-in.
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.
- Does not override other conditions if they are true and evaluated first.
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).

## Output
Songting Hotel (when condition a is true and first valid condition)
