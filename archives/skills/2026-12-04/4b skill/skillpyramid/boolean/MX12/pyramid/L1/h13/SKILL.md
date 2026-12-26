---
name: MX-mx12-h13
description: |
  Assigns priority P2 when service failure is reported, customer is unaffected, and sender is executive or requests urgent action.
---

# MX-mx12-h13

## Purpose
Sets email priority to P2 under specific conditions involving service failure, customer impact, and sender authority.

## When to Use
- Emails reporting service failure (a = true)
- Emails where customer is not affected (b = false)
- Emails from executives (e = true) or requesting urgent action (f = true)

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a is true, b is false, and (e or f) is true | provides: priority level]
If the reused skill returns P2, confirm the priority. Otherwise, apply default P3.

## Verification
- Ensure the reuse reference triggers only when a = true, b = false, and (e or f) = true
- Validate priority is correctly set to P2 under these conditions
- Confirm default P3 applies when conditions are not met

## Constraints / Guardrails
- Only use the reuse reference when a = true, b = false, and (e or f) = true
- Do not override the determine-email-priority logic
- Maintain strict condition order from the shared priority evaluation system

## Output
Priority level (P2 if conditions are met, otherwise P3)
