---
name: mx-mx05-h01
description: |
  Determines priority when sender is an executive (e) with no other conditions, using service-failure-p0-trigger for P0 override.
---

# Executive Priority Evaluation

## Purpose
Identifies emails from executives (e) with no other priority conditions, using service-failure-p0-trigger to detect P0 triggers first.

## When to Use
When evaluating email priority for executive senders with no other overriding conditions.

## Inputs / Expected Context
- Email metadata (sender role)
- Priority conditions (a, b, c, d, f) evaluation status

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure | provides: P0 trigger]
2. If service failure (a) is detected, assign P0 priority.
3. If not, check if sender is executive (e) and all other conditions (b, c, d, f) are false.
4. If true, assign P2 priority.
5. If false, evaluate other priority conditions.

## Verification
Confirm service failure check occurs first via reuse, then executive sender evaluation. Verify P0 override for service failures.

## Constraints / Guardrails
- Service failure (a) takes precedence over executive sender (e)
- Only applies when no other priority conditions (b, c, d, f) are true
- Maintains original P2 assignment for executives with no overriding factors

## Output
Priority level P0 (if service failure detected) or P2 (if executive with no other conditions)
