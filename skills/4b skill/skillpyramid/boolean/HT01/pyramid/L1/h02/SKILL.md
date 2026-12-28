---
name: HT-ht01-h02
description: |
  Selects the default hotel when all conditions (a–f) are false, with the correct option determined by feedback excluding "Hechuan Hotel".
---

# HT-ht01-h02: Default Hotel Selection

## Purpose
Selects the default hotel when all conditions (a–f) are false, with the correct option determined by feedback excluding "Hechuan Hotel".

## When to Use
When all conditions (a–f) are false, and "Hechuan Hotel" is ruled out by feedback.

## Inputs / Expected Context
- Condition a: false
- Condition b: false (train arrival not applicable)
- Condition c: false
- Condition d: false
- Condition e: false
- Condition f: false
- Feedback confirms "Hechuan Hotel" is incorrect.

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]
[reuse skill: HT-ht01-h03 | when: condition b is false | provides: Default Hotel Selection]

## Verification
Confirm that all conditions (a–f) are false and "Hechuan Hotel" is excluded. The default selection is valid if no other conditions apply.

## Constraints / Guardrails
- Only applies when all conditions (a–f) are false.
- Overrides other conditions (a–f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Default Hotel Selection (one of "Songting Hotel", "Yunbo Hotel", or "Qinglan Hotel", excluding "Hechuan Hotel")
