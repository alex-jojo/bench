---
name: MX-mx10-h17
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: EmailPriorityEvaluator | when: email reports customer business impact (b) and no workaround (c) | provides: priority determination based on condition order]

# MX-mx10-h17: Customer Impact with No Workaround

## Purpose
Determine the priority of an email when both customer business impact (b) and no workaround (c) are present, delegating to the shared priority evaluation logic.

## When to Use
- When evaluating emails where customer business is affected (b) and no workaround is available (c), overriding other factors like deadlines (d) or executive involvement (e) per the shared priority rules.

## Inputs / Expected Context
- Email content indicating customer business impact (b) and no workaround (c).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
1. [reuse skill: EmailPriorityEvaluator | when: email reports customer business impact (b) and no workaround (c) | provides: priority determination based on condition order]
2. The shared evaluator checks conditions in sequence: a (service failure) → c (no workaround) → b (customer affected) → d (deadline) → e (executive) → f (urgent request).
3. The first true condition assigns the priority (P0, P1, P2, or P3), with P2 applied if c is true.

## Verification
- Confirm the reuse reference correctly triggers the shared priority evaluator.
- Validate that b AND c together activate the shared logic, ensuring P2 is assigned as per the shared part's workflow.
- Ensure the shared evaluator respects the condition order (a → c → b → d → e → f).

## Constraints / Guardrails
- The reuse reference is only active when both b and c are true.
- The shared evaluator's condition order must remain unchanged.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions, with P2 prioritized when both b and c are true.
