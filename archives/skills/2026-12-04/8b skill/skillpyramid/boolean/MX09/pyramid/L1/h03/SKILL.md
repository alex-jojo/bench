---
name: mx-mx09-h03
description: |
  Determines email priority based on executive sender or urgent request when other conditions are unmet
---

# MX-mx09-h03 Email Priority Rule

## Purpose
Assigns **P2** priority to emails from executives (e) or with explicit urgent requests (f) when no service failure (a), customer impact (b), deadline (d), or workaround (c) is present.

## When to Use
- When evaluating emails from executives (e) or with urgent requests (f)
- When other priority conditions (a, b, c, d) are not met
- As a fallback rule when no higher-priority conditions apply

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. [reuse skill: priority-assignment-conditions | when: a, b, or c are present | provides: P0 priority]
2. [reuse skill: priority-assignment-conditions | when: d or e are present but a/b/c are absent | provides: P1 priority]
3. [reuse skill: priority-assignment-conditions | when: f is present but a/b/c/d/e are absent | provides: P2 priority]
4. [reuse skill: priority-assignment-conditions | when: none of a-f apply | provides: P3 default]

## Verification
- Confirm absence of a/b/c in emails with e/f for P2
- Validate that d/e apply but a/b/c are absent for P1
- Ensure f is true but other conditions are false for P2
- Cross-check with historical feedback records

## Constraints / Guardrails
- **Absolute Priority**: a/b/c always override d/e/f
- **Non-Negotiable**: Even executives (e) or deadlines (d) cannot elevate priority beyond P0 if a/b/c apply
- **Ordered Evaluation**: Conditions are strictly evaluated in sequence (1 > 2 > 3)

## Output
- **P2** when e/f present and a/b/c/d absent
- **P1** when d/e present but a/b/c absent
- **P0** when a/b/c present
- **P3** as default when none of a-f apply
