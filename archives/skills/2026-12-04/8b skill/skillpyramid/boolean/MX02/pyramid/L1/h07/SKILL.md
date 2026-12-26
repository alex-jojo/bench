---
name: mx-mx02-h07
description: |
  Evaluates email priority using shared executive/deadline determinant logic with delegated e/d evaluation
---

# Email Priority Evaluation (Shared Logic)

## Purpose
Determines email priority by leveraging the shared executive sender (e) and deadline (d) evaluation logic from the priority-determinant-e-d skill, then applies secondary conditions for final prioritization.

## When to Use
- Emails with potential executive sender (e) or deadline (d) indicators
- When standard priority conditions (a, b, c, f) need to be evaluated alongside executive/deadline factors

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Service failure status (a)
- Customer impact status (b)
- Workaround availability (c)
- Urgent request (f)

## Workflow
1. [reuse skill: priority-determinant-e-d | when: email has deadline (d) or executive sender (e) | provides: priority level]
2. If priority is not determined by e/d, evaluate service failure (a) and customer impact (b) for P0
3. If no service failure or customer impact, check for deadline (d), executive sender (e), or urgent request (f) for P1
4. If no such conditions, check for no workaround (c) for P2
5. Default to P3 if none of the above conditions are met

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate overrides of other conditions (a, b, c, f) when applicable
- Ensure proper handling of deadline/service failure conflicts

## Constraints / Guardrails
- Prioritizes e/d over other conditions in the evaluation order
- Maintains original condition precedence rules from the source skill
- Assumes e/d are evaluated first via the shared skill before other conditions

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
