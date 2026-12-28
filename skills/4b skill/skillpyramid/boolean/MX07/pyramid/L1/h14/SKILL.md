---
name: MX-mx07-h14
description: |
  Uses the priority-determination skill to evaluate email priority based on predefined conditions.
---

# MX-mx07-h14

## Purpose
Leverage the priority-determination skill to assess email urgency using structured condition-checking.

## When to Use
- When prioritizing email responses for task management
- When determining customer support triage levels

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
- Validate conditions are processed in strict order (a → b → c → d → e → f)
- Ensure default P3 is applied when no conditions are met

## Constraints / Guardrails
- Conditions must be evaluated in sequence as defined by priority-determination
- Deadlines and executive status override customer impact in prioritization
- Urgent requests override all conditions except service failure

## Output
Priority level (P0, P1, P2, or P3) determined by the first applicable condition
