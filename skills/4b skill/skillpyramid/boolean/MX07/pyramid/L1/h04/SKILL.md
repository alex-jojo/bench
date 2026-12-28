---
name: MX-mx07-h04
description: |
  Determines email priority by delegating to the priority-determination skill when no workaround is available (c).
---

# MX-mx07-h04: Email Priority Determination (No Workaround)

## Purpose
Delegate priority determination to the priority-determination skill when no workaround is available (c).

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
1. Check if c (no workaround available) is true → [reuse skill: priority-determination | when: c | provides: priority level]
2. Else, follow the priority-determination skill's condition-checking process

## Verification
- Confirm priority assignment matches the priority-determination skill's output when c is true
- Validate that the reuse reference is correctly applied for c conditions
- Ensure the skill delegates to priority-determination only when c is true

## Constraints / Guardrails
- Delegation to priority-determination occurs only when c is true
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f)
- Deadlines (d) and executive status (e) have priority over customer impact (b)
- Urgent requests (f) override all conditions except service failure (a)
- Workaround availability (c) takes precedence over customer impact (b)

## Output
Priority level (P0, P1, P2, or P3) based on the priority-determination skill's evaluation
