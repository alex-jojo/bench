---
name: ht-ht02-h16
description: |
  Selects Qinglan Hotel when condition a (meeting starts strictly before 09:00 on check-in day) is the first true condition
---

# HT-ht02-h16: Qinglan Hotel (Condition a)

## Purpose
Selects Qinglan Hotel when condition a (meeting starts strictly before 09:00 on check-in day) is the first true condition in the evaluation priority sequence.

## When to Use
- When evaluating hotel selection with an early morning meeting
- When condition a is the first true condition in the evaluation priority

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition evaluation results from the shared priority check

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a, b, c, default | provides: first true condition]
2. If the first true condition is **a**, select **Qinglan Hotel**
3. If the first true condition is not **a**, defer to other condition-specific skills

## Verification
- Confirm condition a is true and selected hotel matches Qinglan Hotel
- Validate that other conditions (b, c, default) are not evaluated when a is true

## Constraints / Guardrails
- Only applies when condition a is the first true condition
- Requires proper evaluation order via shared skill
- Does not handle hotel selection for other conditions

## Output
Qinglan Hotel selection when condition a is the first true condition in the evaluation
