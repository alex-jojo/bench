---
name: mx-mx02-h16
description: |
  Determines email priority when no workaround is available (c = true) and other conditions are false, delegating to the shared condition-priority-evaluation skill
---

## Purpose
Handles priority assignment for emails with no workaround (c = true) and no other triggering conditions, delegating to the shared condition evaluation logic.

## When to Use
- When an email explicitly states "no workaround is available" (c = true) and no other conditions (a, b, d, e, f) are met.

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. Confirm c = true (no workaround available)
2. Verify all other conditions (a, b, d, e, f) are false
3. [reuse skill: condition-priority-evaluation | when: c = true and others false | provides: priority based on first true condition]

## Verification
- Ensure c is true and all other conditions are false
- Confirm the shared skill returns P1 as per condition 2 (c OR f) when c is true

## Constraints / Guardrails
- Only applicable when c = true and no other conditions are met
- Must delegate to the shared skill for priority calculation

## Output
- Priority level P1 when no workaround is available and no other conditions are met
