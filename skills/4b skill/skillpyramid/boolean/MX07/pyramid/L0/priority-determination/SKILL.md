---
name: priority-determination
description: |
  Determine email priority based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request in sequence, defaulting to P3 if none apply.
---

# Priority Determination

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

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
[reuse skill: priority-determination | when: a is true | provides: P0]
[reuse skill: priority-determination | when: b is true | provides: P1]
[reuse skill: priority-determination | when: c is true | provides: P2]
[reuse skill: priority-determination | when: d is true | provides: P0]
[reuse skill: priority-determination | when: e is true | provides: P2]
[reuse skill: priority-determination | when: f is true | provides: P0]
[reuse skill: priority-determination | when: none apply | provides: P3]

## Verification
- Confirm priority assignment matches the first true condition in the sequence
- Validate that all six factors are evaluated in order
- Ensure default P3 is applied when no conditions are met

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f)
- Deadlines (d) and executive status (e) have priority over customer impact (b)
- Urgent requests (f) override all conditions except service failure (a)
- Workaround availability (c) takes precedence over customer impact (b)

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition in the evaluation sequence
