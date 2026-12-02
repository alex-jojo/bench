---
name: HT-ht02-h03
description: |
  Determine the contract hotel based on the first true condition in the evaluation sequence, with a reuse reference for condition a (meeting before 09:00).
---

# Trip Hotel Selection with Condition Evaluation

## Purpose
Select the contract hotel based on the first true condition in the evaluation sequence, delegating to a specialized skill when condition a (meeting before 09:00) is true.

## When to Use
- When evaluating the first true condition among a, b, c, d, e, or f.
- Specifically, delegate to the "select-songting-for-meeting-before-0900" skill when condition a is true and is the first valid condition.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Other conditions (b, c, d, e, f) and their respective truth values.
- The destination city, check-in date, and stay duration.

## Workflow
1. Evaluate conditions in order: a → b → c → d → e → f.
2. If condition a is true (meeting before 09:00) and is the first valid condition:
   [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel selection]
3. If condition a is false, proceed to evaluate the next condition (b, c, d, e, or f) in sequence.
4. Use the first true condition's logic to select the hotel, following the default if all conditions are false.

## Verification
- Confirm the meeting time is strictly before 09:00 on the day after check-in.
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.
- Validate that the reuse reference is only triggered when condition a is the first true condition.

## Constraints / Guardrails
- The reuse reference applies only when condition a is true and is the first valid condition in the evaluation sequence.
- Does not override other conditions if they are true and evaluated first.
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).
- Maintains the original logic for conditions b, c, d, e, and f.

## Output
The contract hotel selected based on the first true condition in the evaluation sequence, with Songting Hotel used when condition a is true and is the first valid condition.
