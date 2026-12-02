---
name: ht11-h04-hechuan-selection
description: |
  Selects Hechuan Hotel when condition `a` is true using shared condition evaluation logic
---

# HT-ht11-h04: Hechuan Hotel Selection Rule

## Purpose
Selects Hechuan Hotel when condition `a` (meeting before 09:00 on check-in day) is true, using shared condition evaluation logic.

## When to Use
- When evaluating hotel selection with condition `a` priority
- As part of condition evaluation workflow

## Inputs / Expected Context
- Reuse of shared condition evaluation logic
- Task-specific hotel options including Hechuan Hotel

## Workflow
[reuse skill: condition-evaluation-logic | when: condition a is true | provides: Hechuan Hotel selection]
1. Evaluate conditions a > b > c > d > e > f using shared logic
2. If condition `a` is true, select **Hechuan Hotel** as per observation H04
3. If condition `a` is false, follow shared logic for subsequent conditions

## Verification
- Confirm condition `a` evaluation precedes other conditions
- Validate Hechuan Hotel selection when `a` is true
- Ensure no override by other conditions unless explicitly defined

## Constraints / Guardrails
- Only applies when condition `a` is true
- Does not override condition priority order
- Requires shared logic for full evaluation

## Output
Hotel name: **Hechuan Hotel** (when condition `a` is true)
