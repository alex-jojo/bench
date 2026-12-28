---
name: MX-mx07-h05
description: |
  Determine email priority using a standardized condition-checking process to evaluate service failure, customer impact, workaround availability, deadline, executive status, and urgent request.
---

# MX-mx07-h05: Email Priority Determination

## Purpose
Delegate priority calculation to a standardized process that evaluates service failure, customer impact, workaround availability, deadline, executive status, and urgent request in sequence.

## When to Use
- When assessing email urgency for task management
- When determining response prioritization for customer support
- When evaluating workflow automation rules

## Inputs / Expected Context
- a: Service failure reported (true/false)
- b: Customer business affected (true/false)
- c: No workaround available (true/false)
- d: Deadline stated (true/false)
- e: Sender is executive (true/false)
- f: Urgent request explicitly made (true/false)

## Workflow
[reuse skill: priority-determination | when: a, b, c, d, e, f | provides: priority level evaluation]
Evaluate the email's priority using the standardized condition-checking process.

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
