---
name: MX-mx03-h17
description: |
  **Skill for Future Cases:** Assign P1 when both deadline (d) and urgent request (f) are present, leveraging shared P0 rule for executive-urgent cases.
---

# Skill for Future Cases

## Purpose
Assign P1 priority when a deadline (d) and urgent request (f) are present, while delegating P0 priority determination to the shared executive-urgent-action-p0 rule.

## When to Use
When an email contains a deadline (d) and urgent request (f), or when an executive (e) explicitly requests urgent action (f).

## Inputs / Expected Context
- e (sender is an executive)
- f (explicit request for urgent or immediate action)
- d (deadline for completing the work)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 priority]
2. If the above rule does not apply, check if the email contains both a deadline (d) and an explicit request for urgent action (f).
3. If both d and f are true, assign P1 priority.
4. If only d or f is present, further conditions may apply (unresolved in this example).

## Verification
- Confirm e and f for P0 via reuse reference.
- If not, validate d and f for P1 assignment.

## Constraints / Guardrails
- This rule delegates P0 priority determination to the shared executive-urgent-action-p0 skill.
- Does not apply if either e or f is false.

## Output
P0 priority if e and f are true (via reuse); P1 if d and f are true; otherwise, unresolved.
