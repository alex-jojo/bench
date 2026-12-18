---
name: mx-mx12-h08
description: |
  Determines priority when shared condition 1 (evaluate-condition-1) does not apply, focusing on deadline-urgency conflicts without executive senders.
---

# MX-mx12-h08 Priority Evaluation

## Purpose
Determines priority when the shared condition 1 (evaluate-condition-1) does not trigger P0, specifically handling cases with deadlines (d) and urgent requests (f) from non-executives (e is false).

## When to Use
After evaluating condition 1 via [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 trigger]. Used when no P0 trigger is found but d and f exist without e.

## Inputs / Expected Context
- d: Stated deadline in email
- f: Explicit urgent/immediate request
- e: Sender is not an executive

## Workflow
1. [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 trigger]
2. If P0 not triggered:
   3. Check if (d AND f) is true AND e is false
   4. If true, assign P1
   5. Else, proceed to evaluate subsequent conditions

## Verification
Confirm P1 is assigned when (d AND f) with e false, and P0 is deferred to evaluate-condition-1. Ensure no priority is set when neither condition applies.

## Constraints / Guardrails
- Only applies when evaluate-condition-1 does not trigger P0
- Requires explicit d, f, and absence of e
- Does not handle cases where e is true or P0 conditions are met

## Output
P1 if (d AND f) with e false; otherwise, continue to evaluate other conditions
