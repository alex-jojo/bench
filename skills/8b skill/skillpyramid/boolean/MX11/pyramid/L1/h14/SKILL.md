---
name: mx-priority-check
description: |
  Determines priority based on service failure, customer impact, executive sender, or urgent request.
---

## Skill: Priority Determination with Executive Urgency Check

## Purpose
Assigns priority (P0, P1, P2, P3) based on service failure, customer impact, executive sender, or urgent request.

## When to Use
- Email contains service failure (a)
- Email contains customer impact (b)
- Sender is an executive (e)
- Email explicitly requests urgent action (f)

## Inputs / Expected Context
- Service failure status (a)
- Customer impact status (b)
- Sender's role (e)
- Urgent request status (f)

## Workflow
1. Check if service failure (a) and customer impact (b) are both true. If yes, assign P0.
2. If not, check if sender is an executive (e) or explicitly requests urgent action (f). If either is true, use [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority].
3. If neither a and b nor e or f are true, proceed with other conditions (like f AND d, etc.)

## Verification
- Confirm P0 when a and b are true
- Ensure P2 when e or f is true (after a and b are false)
- Validate fallback conditions for P1/P3 when no higher-priority factors apply

## Constraints / Guardrails
- P0 takes precedence over all other conditions
- Executive urgency (e/f) only applies when a and b are false
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions

## Output
Priority level (P0, P1, P2, or P3)
