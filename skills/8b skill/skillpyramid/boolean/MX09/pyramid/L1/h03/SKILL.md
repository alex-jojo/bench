---
name: mx-mx09-h03
description: |
  Assign priority based on urgency conditions, reusing executive/service failure checks
---

# Priority Assignment with Executive/Service Failure Check

## Purpose
Assign email priority using a reusable executive/service failure check before evaluating other urgency factors.

## When to Use
- Emails requiring priority assignment
- When executive sender (e) or service failure (a) may apply

## Inputs / Expected Context
- Email content with sender role (e)
- Email content indicating service failure (a)
- Explicit urgent request (f)
- Deadline (d)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 trigger]
2. If executive/service failure detected, assign **P0**
3. Else, check for explicit urgent request (f). If true, assign **P2**
4. Else, check for deadline (d). If true, assign **P1**
5. Else, default to **P3**

## Verification
- Confirm executive/service failure detection via shared skill
- Validate P0 assignment for e/a cases
- Ensure P2 for explicit urgent requests (f) when e/a not present
- Default to P3 for non-urgent, non-deadlined emails

## Constraints / Guardrails
- Executive/service failure (e/a) takes precedence over other factors
- Explicit urgent request (f) overrides deadline (d) when both present
- Maintains original priority hierarchy while adding reusable checks

## Output
- **P0** for executive (e) or service failure (a)
- **P2** for explicit urgent request (f) without e/a
- **P1** for deadlines (d) without e/a/f
- **P3** for standard priority cases
