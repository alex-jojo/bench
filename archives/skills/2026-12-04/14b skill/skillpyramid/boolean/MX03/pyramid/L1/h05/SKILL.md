---
name: MX-mx03-h05
description: |
  Assign P1 when a deadline (d) and urgent request (f) are present, deferring to P0 if executive sender (e) and urgent request (f) are both true.
---

# Email Priority Rule for Deadline and Urgent Request

## Purpose
Assign P1 priority when both a stated deadline (d) and urgent request (f) are present, but use P0 priority if the sender is an executive (e) and explicitly requests urgent action (f).

## When to Use
When an email contains:
- A stated deadline (d)
- An explicit request for urgent or immediate action (f)
- No higher-priority conditions (e.g., e + f for P0)

## Inputs / Expected Context
- d (stated deadline)
- f (explicit urgent request)
- e (sender is an executive) [checked via local reuse reference]

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 priority]
2. If P0 is assigned via the reuse reference, skip remaining steps.
3. Check if a stated deadline (d) is present.
4. Check if the sender explicitly requests urgent or immediate action (f).
5. If both d and f are true, assign P1 priority.
6. If only d or only f is true, assign P2 or P3 based on other conditions (not specified here).

## Verification
- Confirm e and f are checked first via local reuse reference.
- Validate P0 is assigned when e and f are true.
- Ensure P1 is assigned only when d and f are true and e is false.

## Constraints / Guardrails
- The executive-urgent-action-p0 rule takes precedence over all other conditions.
- This rule does not apply if either d or f is false.
- P1 assignment requires both d and f to be explicitly true.

## Output
P0 or P1 priority assigned based on condition checks.
