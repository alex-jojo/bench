---
name: MX-mx03-h07
description: |
  Determine priority based on workaround availability, urgency, and executive sender status. Prioritize P0 when an executive explicitly requests urgent action, overriding other conditions.
---

# MX-mx03-h07: Priority Rule with Executive Urgency Override

## Purpose
Determine priority based on workaround availability, urgency, and executive sender status. Prioritize P0 when an executive explicitly requests urgent action, overriding other conditions.

## When to Use
When evaluating priority for emails with a workaround available (¬c) and urgency (d/f), or when an executive sender (e) explicitly requests urgent action (f).

## Inputs / Expected Context
- e (sender is an executive)
- f (explicit request for urgent or immediate action)
- ¬c (workaround is available)
- d (deadline stated)
- b (customer's business affected)
- c (no workaround available)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority override]
2. If the reuse reference triggers (e AND f), assign P0 and skip remaining steps.
3. If ¬c is true (workaround available) and (d OR f) is true (deadline or urgent request), proceed to step 4.
4. Check if b (customer's business affected) AND c (no workaround) are both true. If yes, assign P1 (default for blocked business with workaround). If not, assign P3.
5. If ¬c is false (no workaround), apply other priority rules not covered here.

## Verification
- Confirm e and f are both true in the email. If so, validate P0 is assigned via reuse reference without further checks.
- If e or f is false, confirm ¬c and (d OR f) are true, and validate P3 is assigned unless b AND c are true (assign P1).

## Constraints / Guardrails
- The executive urgency override (e AND f) takes precedence over all other conditions.
- This rule applies only when ¬c (workaround available) is true, unless overridden by the executive urgency rule.
- Does not apply if e or f is false.

## Output
Priority level (P0, P1, or P3) based on the above conditions.
