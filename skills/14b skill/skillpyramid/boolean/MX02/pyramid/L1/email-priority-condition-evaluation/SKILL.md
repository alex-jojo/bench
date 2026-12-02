---
name: email-priority-condition-evaluation
description: |
  Determine email priority (P0-P3) by evaluating six conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) in a structured hierarchy according to organizational policy.
---

# Email Priority Condition Evaluation

## Purpose
Evaluate six predefined email conditions in a specific order to assign a priority level (P0-P3) based on organizational rules.

## When to Use
When assessing the urgency of an email requiring service action, particularly in support or operations triage scenarios.

## Inputs / Expected Context
- Email content containing any of the six conditions (a-f)
- Organizational priority policy rules
- No prior context required beyond the email content

## Workflow
1. Evaluate conditions in the following order:
   a. Check if service failure (a) and business impact (b) with no workaround (c) → P0
   b. Check if deadline (d) and executive sender (e) → P0
   c. Check if deadline (d) and urgent request (f) → P0
   d. Check if executive sender (e) and urgent request (f) → P0
   e. Check if service failure (a) and deadline (d) → P0
   f. Check if service failure (a) and business impact (b) → P1
   g. Check if urgent request (f) or no workaround (c) → P2
   h. Check if deadline (d) or executive sender (e) → P1
   i. Check if service failure (a) → P1
   j. Check if business impact (b) → P1
   k. Default to P3 if all conditions fail
2. Use the first true condition in the evaluation sequence to determine priority.

## Verification
Confirm priority matches the first true condition in the evaluation sequence, with P3 as the fallback when no conditions apply.

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence
- No condition can override a previously evaluated true condition
- Default priority (P3) only applies when all conditions are false

## Output
Assigned priority level (P0-P3) based on condition evaluation hierarchy
