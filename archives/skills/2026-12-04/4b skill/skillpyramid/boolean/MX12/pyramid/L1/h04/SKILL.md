---
name: MX-mx12-h04
description: |
  The email's priority was incorrectly labeled as P3. The correct priority is **P2** based on the first true condition (c: no workaround available).
---

# Determine Email Priority for MX-mx12-h04

## Purpose
Assigns an email priority (P0-P3) using the standardized logic from the determine-email-priority skill.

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
[reuse skill: determine-email-priority | when: c is true | provides: priority calculation based on first true condition]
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
