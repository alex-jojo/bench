---
name: mx-mx12-h04
description: |
  Determines P0 priority using shared condition evaluation and additional urgency factors
---

# MX-mx12-h04: Priority Evaluation with Urgency Factors

## Purpose
Evaluates email priority by first checking for service failure/customer impact or no workaround (via shared skill), then assessing urgency factors like deadlines, executives, and urgent requests.

## When to Use
When determining email priority under the policy's condition hierarchy. This skill first checks for P0 triggers using shared logic, then evaluates additional urgency factors.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated in email
- e: Sender is an executive
- f: Explicit request for urgent/immediate action

## Workflow
1. [reuse skill: evaluate-condition-1 | when: email priority check | provides: P0 trigger based on (a AND b) OR c]
2. If evaluate-condition-1 returns true, assign P0 priority
3. If not, check if any of d (deadline), e (executive), or f (urgent request) are present
4. If any are true, assign P0 priority
5. If none are true, proceed to evaluate subsequent conditions

## Verification
Confirm P0 is assigned when:
- (a AND b) OR c is true (via shared skill)
- OR any of d/e/f are true
Ensure no priority is set when both conditions are false

## Constraints / Guardrails
- Must first check shared condition evaluation before urgency factors
- Only applies when no workaround (c) is explicitly stated or urgency factors (d/e/f) are present
- Does not account for business impact without service failure (handled by shared skill)

## Output
P0 if (a AND b) OR c is true, or if d/e/f are present; otherwise, continue to evaluate other conditions
