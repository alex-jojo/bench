---
name: mx-mx12-h07
description: |
  Determines email priority by reusing evaluate-condition-1 for P0 checks, then evaluating P1 urgency based on executive sender or urgent request.
---

# MX-mx12-h07 Priority Evaluation

## Purpose
Assigns email priority by reusing the evaluate-condition-1 skill for P0 checks and handling subsequent P1 urgency based on executive sender or urgent request.

## When to Use
When evaluating email priority under the policy's condition hierarchy. This skill delegates P0 condition checks to evaluate-condition-1 and handles P1 urgency evaluation.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- e: Sender is an executive
- f: Explicit urgent request

## Workflow
1. [reuse skill: evaluate-condition-1 | when: checking P0 conditions | provides: P0 priority]
   - If (a AND b) OR c is true, assign P0 priority
   - If not, proceed to next condition

2. Check if e (sender is executive) OR f (urgent request) is true
   - If yes, assign P1 priority
   - If not, proceed to evaluate other conditions (e.g., deadlines)

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. If not, verify P1 is assigned when e OR f is true. Ensure no priority is set when both conditions are false.

## Constraints / Guardrails
- Must evaluate P0 conditions first in the priority hierarchy
- Does not account for deadlines (d) or other lower-priority conditions
- Only applies when no workaround (c) is explicitly stated

## Output
P0 if (a AND b) OR c is true; P1 if e OR f is true and P0 conditions are not met; otherwise continue to evaluate other conditions
