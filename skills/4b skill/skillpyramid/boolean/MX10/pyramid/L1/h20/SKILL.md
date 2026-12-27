---
name: MX-mx10-h20
description: |
  Determines email priority using the EmailPriorityEvaluator skill, which assesses conditions in sequence to assign the correct priority level.
---

# MX-mx10-h20

## Purpose
Evaluate email priority by delegating to the EmailPriorityEvaluator skill, which systematically checks conditions in order to determine the appropriate priority level.

## When to Use
- When an email requires priority determination based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
1. [reuse skill: EmailPriorityEvaluator | when: email contains conditions a-f | provides: priority evaluation]
2. The EmailPriorityEvaluator skill evaluates conditions in the following order:
   a. Check if the email reports a service failure (**a**): If true, assign **P0**.
   b. Else, check if no workaround is available (**c**): If true, assign **P2**.
   c. Else, check if the customer's business is affected (**b**): If true, assign **P1**.
   d. Else, check if a deadline is stated (**d**): If true, assign **P0**.
   e. Else, check if the sender is an executive (**e**): If true, assign **P2**.
   f. Else, check if urgent action is explicitly requested (**f**): If true, assign **P0**.
   g. Default: Assign **P3**.

## Verification
- Confirm that the EmailPriorityEvaluator skill is correctly triggered with the email's conditions.
- Validate that the priority is assigned based on the first true condition in the specified order.
- Ensure the default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
