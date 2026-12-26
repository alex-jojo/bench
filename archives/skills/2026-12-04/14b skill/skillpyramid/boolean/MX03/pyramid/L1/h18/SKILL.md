---
name: MX-mx03-h18
description: |
  Provisional Skill for Priority Determination with Executive Urgent Action Rule
---

# Provisional Skill for Priority Determination with Executive Urgent Action Rule

## Purpose
Determine email priority by evaluating conditions a, b, c in order, with an override for executive-urgent-action-p0 when e AND f are true.

## When to Use
When evaluating an email's priority, especially when a deadline (d) is present, the sender is an executive (e), and/or the sender requests urgent action (f).

## Inputs / Expected Context
- Email content with observable flags: a (service failure), b (business affected), c (no workaround), d (deadline), e (executive sender), f (urgent request)
- Priority determination rules (a > b > c > d)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority]
2. If the reuse reference above triggers (e AND f are true), assign P0 and skip remaining steps.
3. Check if service failure (a) is true. If yes, assign P0.
4. Check if customer’s business is affected (b). If yes, assign P1.
5. Check if no workaround is available (c). If yes, assign P2.
6. If none of a, b, c are true, assign P3.

## Verification
- Confirm e and f are both true in the email (via reuse reference).
- Validate that the priority is set to P0 without further evaluation.
- If reuse reference fails, verify a, b, c in order and ensure P2 is assigned when c is true.

## Constraints / Guardrails
- The executive-urgent-action-p0 rule takes precedence over all other conditions.
- This rule does not apply if either e or f is false.
- If e and f are false, revert to the original a, b, c evaluation order.

## Output
Assigned priority level (P0, P1, P2, or P3) based on evaluation rules.
