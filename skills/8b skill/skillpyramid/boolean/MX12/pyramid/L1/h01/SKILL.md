---
name: mx-mx12-h01
description: |
  Determines email priority by evaluating service failure, customer impact, or no workaround availability before checking deadlines and urgent requests.
---

# MX-mx12-h01: Priority Evaluation with Condition Check

## Purpose
Evaluates email priority by first checking if service failure with customer impact or no workaround exists (triggering P0), then assessing deadlines and urgent requests.

## When to Use
When determining email priority under the policy's condition hierarchy. This skill delegates condition evaluation to a shared atomic skill.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Stated deadline for completing work
- e: Sender is an executive
- f: Explicit request for urgent or immediate action

## Workflow
1. [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 priority check]
2. If P0 is not triggered, check for stated deadline (d) and urgent request (f)
3. If both d and f are true, assign P0
4. If only d or f is true, assign P1
5. If neither is true, default to P3

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. Ensure P1 is assigned for d/f, and P3 is default when no conditions apply.

## Constraints / Guardrails
- Must delegate condition evaluation to evaluate-condition-1 first
- Does not handle executive sender (e) or workaround availability (c) directly
- Prioritizes shared condition checks over deadline/urgency checks

## Output
P0 if (a AND b) OR c is true, P1 if d or f is true, or P3 as default
