---
name: email-priority-determination
description: |
  Determine email priority based on hierarchical condition evaluation
---

# Email Priority Determination

## Purpose
Assign priority (P0-P3) to emails using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## When to Use
When evaluating email priority according to organizational policy with explicit condition precedence rules.

## Inputs / Expected Context
- Email content containing: 
  - Service failure (a)
  - Business impact (b)
  - Workaround availability (c)
  - Deadline (d)
  - Executive sender (e)
  - Urgent request (f)

## Workflow
1. Check if service failure (a) + business impact (b) + no workaround (c) → P0
2. If not, check if business impact (b) OR no workaround (c) OR deadline (d) → P1
3. If not, check if executive sender (e) OR urgent request (f) → P2
4. Default to P3 if none of the above conditions are met

## Verification
Confirm that conditions are evaluated in strict hierarchical order and higher-priority conditions override lower ones.

## Constraints / Guardrails
- Conditions must be evaluated in exact sequence
- Higher conditions (P0/P1) override lower ones (P2/P3)
- Default P3 only applies when no conditions are met

## Output
Assigned priority level (P0-P3) based on condition evaluation hierarchy
