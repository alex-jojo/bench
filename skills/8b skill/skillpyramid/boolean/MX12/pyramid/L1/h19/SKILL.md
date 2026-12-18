---
name: mx-mx12-h19
description: |
  Determines email priority by first checking for P0 conditions using the shared evaluation skill, then assessing executive urgency or explicit urgent requests for subsequent prioritization.
---

# MX-mx12-h19 Priority Evaluation

## Purpose
Assigns email priority by first checking for P0 conditions using the shared evaluation skill, then assessing executive urgency or explicit urgent requests for subsequent prioritization.

## When to Use
When evaluating email priority under the policy's condition hierarchy. This skill delegates P0 evaluation to a shared skill before handling secondary conditions.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- e: Sender is an executive
- f: Explicit urgent request

## Workflow
1. [reuse skill: evaluate-condition-1 | when: service failure or no workaround | provides: P0]
   - If P0 is assigned, return P0
2. Check if e (executive) or f (urgent request) is true
   - If true, assign P2
3. If both conditions are false, proceed to evaluate subsequent conditions (e.g., deadlines)

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. Confirm P2 is assigned when e or f is true despite service failures. Ensure no priority is set when both conditions are false.

## Constraints / Guardrails
- Must evaluate P0 conditions first using the shared skill
- Does not account for deadlines or other secondary factors
- Only applies when the shared condition evaluation does not trigger P0

## Output
P0 if (a AND b) OR c is true; P2 if e or f is true; otherwise, continue to evaluate other conditions
