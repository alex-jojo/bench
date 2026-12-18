---
name: mx-mx03-h09
description: |
  Determines priority when sender is executive without deadline
---

# Priority for Executive Emails Without Deadline

## Purpose
Assigns priority to emails from executives when no deadline is specified, using the general condition evaluation framework.

## When to Use
When evaluating emails from executives (e) with no stated deadline (d), delegating to the general condition evaluation skill.

## Inputs / Expected Context
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)
- f (urgent request)

## Workflow
[reuse skill: condition-evaluation-priority | when: e ∧ ¬d | provides: priority based on condition order]

## Verification
Confirm priority is determined by the general condition evaluation logic, with executive status (e) and no deadline (d) triggering condition 3.

## Constraints / Guardrails
- Delegates to the general condition evaluation skill for full logic
- Maintains the original condition order and priority mapping
- Preserves the specific scenario of executives without deadlines

## Output
Priority level (P0-P3) based on the general condition evaluation framework
