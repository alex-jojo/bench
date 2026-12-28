---
name: MX-mx07-h06
description: |
  Determine email priority using a standardized condition-checking process for service failure, customer impact, workaround availability, deadline, executive status, and urgent request.
---

# MX-mx07-h06: Email Priority Determination

## Purpose
Evaluate email priority by delegating to a standardized process that checks conditions in sequence.

## When to Use
- When assessing email urgency based on service status and customer impact
- When determining response prioritization for technical support

## Inputs / Expected Context
- a: Service failure reported (true/false)
- b: Customer business affected (true/false)
- c: No workaround available (true/false)
- d: Deadline stated (true/false)
- e: Sender is executive (true/false)
- f: Urgent request explicitly made (true/false)

## Workflow
[reuse skill: priority-determination | when: a, b, c, d, e, f | provides: priority level]

## Verification
- Confirm priority assignment matches the first true condition in the evaluation sequence
- Validate that all six factors are evaluated in order
- Ensure default P3 is applied when no conditions are met

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f)
- Deadlines (d) and executive status (e) have priority over customer impact (b)
- Urgent requests (f) override all conditions except service failure (a)
- Workaround availability (c) takes precedence over customer impact (b)

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition in the evaluation sequence
