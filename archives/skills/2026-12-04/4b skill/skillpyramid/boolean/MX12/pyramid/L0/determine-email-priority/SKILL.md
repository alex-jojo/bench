---
name: determine-email-priority
description: |
  Determines email priority based on predefined conditions evaluated in order.
---

# Determine Email Priority

## Purpose
Assigns an email priority (P0-P3) based on the first true condition among service failure, customer impact with no workaround, or deadline with executive urgency. Defaults to P3 if none apply.

## When to Use
- Emails requiring urgent action evaluation
- Service failure reports
- Customer business impact assessments
- Deadline and executive sender scenarios

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
1. Check if service failure (a = true) → P0
2. Check if customer affected (b = true) and no workaround (c = true) → P0
3. Check if deadline (d = true), executive (e = true), and urgent (f = true) → P0
4. If none of the above, default to P3

## Verification
- Confirm conditions are evaluated in strict order
- Validate priority matches the first true condition
- Ensure default applies when no conditions are met

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
