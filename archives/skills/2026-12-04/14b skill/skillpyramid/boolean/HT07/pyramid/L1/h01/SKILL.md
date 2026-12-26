---
name: HT-ht07-h01
description: |
  Apply default hotel selection logic when conditions a, b, and c are all false
---

# Hotel Selection Rule for H01

## Purpose
Delegate to the shared default-hotel-selection skill for fallback hotel selection when conditions a, b, and c are all false

## When to Use
Triggered when:
- Condition a (early meeting) is false
- Condition b (train arrival) is false
- Condition c (three-night stay) is false
- No higher-priority conditions (d, e, f) have been evaluated as true

## Inputs / Expected Context
- Evaluation status of conditions a, b, and c
- No other conditions (d, e, f) have been evaluated as true
- Hotel selection process has reached the fallback stage

## Workflow
1. Confirm that conditions a, b, and c are all false
2. Verify no higher-priority conditions (d, e, f) have been evaluated as true
3. [reuse skill: default-hotel-selection | when: a/b/c false | provides: default hotel selection]

## Verification
Check that all three conditions (a, b, c) are explicitly false in the evaluation sequence before applying this rule.

## Constraints / Guardrails
- Only applies as the final fallback in the ordered condition evaluation
- Does not override conditions d, e, or f if they are true
- Requires explicit confirmation that no other conditions have been met
- Relies on the shared default-hotel-selection skill for final decision

## Output
Default hotel selection result provided by the shared default-hotel-selection skill
