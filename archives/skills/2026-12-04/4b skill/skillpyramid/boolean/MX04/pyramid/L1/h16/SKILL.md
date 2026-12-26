---
name: MX-mx04-h16
description: |
  Assigns priority based on email facts, with executive status overriding other conditions
---

# Email Priority Determination

## Purpose
Evaluates email facts to determine priority, with executive sender status overriding other conditions

## When to Use
When assessing email priority based on service failure, deadlines, workarounds, and sender status

## Inputs / Expected Context
- Email content containing service failure (a), deadline (d), no workaround (c), or executive sender (e)
- Email metadata including sender identity

## Workflow
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]
[reuse skill: MX-mx04-h16 | when: deadline (d) or no workaround (c) | provides: P0 or P1 priority]

## Verification
Confirm priority is set to:
1. P1 when sender is executive (e)
2. P0 when deadline (d) is present and e is false
3. P1 when no workaround (c) is present and e is false
4. P3 when all conditions fail

## Constraints / Guardrails
- Executive status (e) takes precedence over other conditions
- Deadline (d) and no workaround (c) only apply when e is false
- Assumes executive status is clearly defined in email context
- Does not override other conditions when multiple facts apply

## Output
Priority level (P0-P3) based on email content and sender status
