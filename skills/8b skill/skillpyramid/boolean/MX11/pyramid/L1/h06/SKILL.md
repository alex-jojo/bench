---
name: mx-email-priority-check
description: |
  Determines email priority based on service failure, deadlines, customer impact, and executive urgency
---

# Email Priority Determination

## Purpose
Assigns priority levels (P0-P3) based on email content using a structured decision framework.

## When to Use
- Emails containing service failures (a)
- Emails with deadlines (d) or customer impact (b)
- Emails requiring urgent action (f) or from executives (e)

## Inputs / Expected Context
- Email content analysis results
- Sender role identification
- Deadline information
- Customer impact assessment

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If email reports service failure (a = true):
   - Prioritize as **P0** regardless of other conditions
3. If deadline (d = true) and customer impact (b = true):
   - Prioritize as **P1**
4. If deadline (d = true) or customer impact (b = true):
   - Prioritize as **P2**
5. Default to **P3** for non-urgent, non-impact emails

## Verification
- Confirm priority is P2 when e or f is true
- Ensure no higher-priority conditions (a, b, d) override

## Constraints / Guardrails
- Service failure (a) always overrides other conditions for P0
- Executive sender (e) and urgent request (f) trigger P2 independently
- Deadline (d) and customer impact (b) conditions are secondary
- Priority assignment must follow the specified condition order

## Output
Priority level (P0, P1, P2, or P3)
