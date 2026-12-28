---
name: MX-mx07-h08
description: |
  Determine email priority using a standardized condition-checking process for service failure, customer impact, deadlines, executive status, workaround availability, and urgent request.
---

# Email Priority Determination

## Purpose
Evaluate email urgency based on service failure, customer impact, deadline, executive status, workaround availability, and urgent request using a standardized condition-checking process.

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
[reuse skill: priority-determination | when: evaluating email priority | provides: condition-based priority assignment]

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
