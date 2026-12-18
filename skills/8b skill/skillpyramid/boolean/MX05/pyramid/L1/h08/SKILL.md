---
name: mx05-h08-priority-evaluation
description: |
  Evaluates email priority by first checking for service failure (a) using a reusable trigger, then assessing executive sender (e) for P0 priority.
---

# Email Priority Evaluation

## Purpose
Determines email priority by first checking for service failure (a) using a reusable trigger, then evaluating executive sender (e) for P0 priority.

## When to Use
When assessing email priority with potential service failure (a) or executive sender (e) conditions.

## Inputs / Expected Context
- Email content with potential service failure (a) or executive sender (e) indicators

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 trigger]
2. If service failure is detected, assign P0 priority.
3. Else, check if sender is an executive (e). If yes, assign P0.
4. Else, evaluate remaining conditions (b, c, d, f) in order.

## Verification
Confirm service failure check is performed first, then executive status evaluation. Validate priority logic follows documented order.

## Constraints / Guardrails
- Must use service-failure-p0-trigger before evaluating executive sender (e)
- Maintains original override logic for executive senders (e)
- Preserves existing condition evaluation order for non-P0 cases

## Output
Priority level (P0, P1, P2, or P3) based on service failure and executive status checks
