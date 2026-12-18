---
name: mx-email-priority
description: |
  Determines email priority by analyzing service failures, business impact, deadlines, executive involvement, and urgent requests using a standardized evaluation framework.
---

## Purpose
Determines email priority by analyzing service failures, business impact, deadlines, executive involvement, and urgent requests using a standardized evaluation framework.

## When to Use
- When assessing the urgency of an email based on technical failures, business impact, or executive involvement
- When the sender is an executive or explicitly requests urgent action

## Inputs / Expected Context
- Email content containing facts about service failure (a), business impact (b), workaround availability (c), deadlines (d), executive sender (e), and urgent requests (f)

## Workflow
1. Extract key facts from the email content
2. [reuse skill: condition-priority-evaluation | when: facts extracted | provides: standardized priority determination]
3. Return the determined priority level (P0-P3)

## Verification
- Confirm the first true condition from the shared evaluation logic was applied
- Validate that all six facts (a, b, c, d, e, f) were used exactly once in condition checks

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- No conditions may be evaluated after the first true one
- All facts must be accounted for in the evaluation process

## Output
- Priority level P0 (most urgent), P1, P2, or P3 (least urgent) based on the first true condition
