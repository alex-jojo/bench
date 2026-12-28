---
name: MX-mx01-h06
description: |
  Determine email priority based on sender role and condition evaluation, incorporating external priority determination logic.
---

# Email Priority Determination for MX-mx01-h06

## Purpose
Assign email priority using a structured evaluation of sender role and condition triggers, leveraging a shared priority determination skill.

## When to Use
- When determining email urgency based on sender role (e) and condition status (a, b, c, d, f).

## Inputs / Expected Context
- Sender role (e): boolean (true if executive)
- Condition a: service failure (boolean)
- Condition b: customer affected (boolean)
- Condition c: no workaround (boolean)
- Condition d: deadline (boolean)
- Condition f: urgent request (boolean)

## Workflow
1. [reuse skill: email-priority-determination | when: sender role (e) or conditions (a, b, c, d, f) | provides: priority level]
2. The shared skill evaluates sender role (e) first, overriding all other conditions. If e is true, priority is P0.
3. If e is false, the shared skill evaluates conditions a, b, c in order, with d and f influencing the outcome as per the shared logic.

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.
- Ensure the shared skill's logic correctly incorporates d and f as per the analysis.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are considered in the shared skill's logic, influencing priority determination beyond the original skill's constraints.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
