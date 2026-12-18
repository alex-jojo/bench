---
name: mx-mx09-h02
description: |
  Prioritize P0 if executive sender (e) or service failure (a), otherwise apply business impact (b) and no workaround (c) rules
---

# Priority Evaluation with Executive/Service Failure Check

## Purpose
Determine email priority using a hierarchical evaluation: first check for executive sender or service failure (P0 triggers), then assess business impact and workarounds.

## When to Use
- Emails requiring priority classification based on sender status and service health
- Scenarios where executive intervention or system failures require immediate attention

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)
- Customer business impact (b)
- Workaround availability (c)
- Deadline (d)
- Urgent request (f)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 trigger]
2. If executive/service failure detected, assign **P0** immediately
3. If not, check if both business impact (b) and no workaround (c) are true
4. If both conditions met, assign **P0** regardless of deadlines
5. If deadline (d) exists and no P0 conditions met, assign **P1**
6. Otherwise, use default priority logic (P2/P3 based on urgency)

## Verification
- Confirm executive status or service failure detection via the referenced skill
- Validate business impact (b) and workaround status (c) when applicable
- Ensure deadlines (d) only override when no P0 conditions are met

## Constraints / Guardrails
- Executive/service failure conditions take precedence over all other factors
- Business impact (b) and no workaround (c) only trigger P0 when both are true
- Deadlines (d) are considered only when P0 conditions are not met
- Explicit urgent requests (f) override deadline-based prioritization

## Output
- **P0** for executives (e) or service failures (a)
- **P0** for blocked customer work (b) with no workaround (c)
- **P1** for urgent deadlines (d) without P0 triggers
- Default priority (P2/P3) for routine issues
