---
name: MX-mx10-h01
description: |
  Determines email priority using a shared evaluator for executive cases.
---

# MX-mx10-h01: Executive Priority Determination

## Purpose
Assigns priority to emails from executives based on shared evaluation criteria.

## When to Use
- When the sender is an executive (e) and no other urgent conditions (a, b, c, d, f) are met.

## Inputs / Expected Context
- Email content with conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: sender is executive (e) | provides: priority evaluation]

## Verification
- Confirm the shared evaluator correctly applies priority rules for executive senders.
- Validate that the evaluator's condition order (a → c → b → d → e → f) is respected.

## Constraints / Guardrails
- The evaluator's condition order must remain unchanged.
- Executive status (e) is only considered after all non-executive conditions (a, c, b, d) are evaluated.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the shared evaluator's logic.
