---
name: mx-mx12-h07
description: |
  Determines email priority by delegating to the shared determine-email-priority skill for conditional evaluation.
---

# Determine Email Priority (Executive Urgency)

## Purpose
Delegates email priority determination to the shared determine-email-priority skill when an executive (e) requests urgent action (f).

## When to Use
- Emails from executives (e) requesting urgent action (f)
- Service failure (a) reports without customer impact (b)
- Deadline (d) scenarios with executive involvement (e)

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: e and f | provides: priority evaluation]
[reuse skill: determine-email-priority | when: a and not b | provides: priority evaluation]

## Verification
- Confirm the shared skill's conditions are applied in strict order
- Validate priority matches the first true condition
- Ensure default applies when no conditions are met

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
