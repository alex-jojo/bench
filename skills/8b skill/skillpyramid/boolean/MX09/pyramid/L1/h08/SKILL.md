---
name: mx-mx09-h08
description: |
  Prioritize P0 using check-executive-or-service-failure for executive senders or service failures, then evaluate other conditions.
---

# MX-mx09-h08 Priority Rule

## Purpose
Determine email priority by first checking executive status or service failure with a dedicated skill, then evaluating other conditions in sequence.

## When to Use
- Emails from executives (e)
- Emails reporting service failures (a)
- Emails with business impact (b)
- Emails with deadlines (d)
- Emails requesting urgent action (f)

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)
- Business impact (b)
- Deadline (d)
- Urgent action request (f)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 trigger]
2. If Condition 1 (from shared skill) is true, assign P0.
3. Else evaluate: `(d AND e) OR (f AND b)` → Condition 2
4. If Condition 2 is true, assign P0.
5. Else evaluate: `(e AND d) OR (f AND a)` → Condition 3
6. If Condition 3 is true, assign P0.
7. Else use default priority (P3)

## Verification
- Confirm check-executive-or-service-failure detects e or a for P0
- Validate Condition 2 and 3 logic against test cases
- Ensure P0 is assigned for executive senders or service failures

## Constraints / Guardrails
- check-executive-or-service-failure condition (e or a) takes precedence over other factors
- Maintains original condition order for consistency
- Preserves existing priority hierarchy

## Output
- **P0** if executive sender (e) or service failure (a)
- **P0** if (d AND e) or (f AND b)
- **P0** if (e AND d) or (f AND a)
- **P3** as default otherwise
