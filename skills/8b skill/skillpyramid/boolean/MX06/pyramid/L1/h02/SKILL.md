---
name: mx-mx06-h02
description: |
  Prioritize emails using shared service failure logic and deadline/urgency checks
---

# Email Priority Assignment with Service Failure Check

## Purpose
Assign email priority using shared service failure logic (P0) and deadline/urgency checks (P1). Reuses core priority assignment logic for service failure (a) and customer impact with no workaround (b AND c).

## When to Use
- Emails requiring priority assignment based on service failure, customer impact, deadlines, or urgency
- Cases where shared priority logic needs to be applied before evaluating lower-priority conditions

## Inputs / Expected Context
- Email content with potential service failure (a), customer impact (b), no workaround (c), deadlines (d), or urgency (f)
- Access to priority-assignment-service-failure skill for shared logic

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: service failure (a) or (b AND c) | provides: P0 assignment]
2. If P0 not assigned:
   - Check for deadline (d) or urgent request (f)
   - If d or f is true: Assign **P1**
   - Else: Proceed to lower-priority evaluation (P2/P3)

## Verification
- Confirm P0 is assigned when service failure (a) or (b AND c) are present
- Verify P1 is assigned when deadline (d) or urgency (f) is detected without higher-priority conditions

## Constraints / Guardrails
- **Shared logic must be evaluated first** before deadline/urgency checks
- **(b AND c) must both be true** to trigger P0 via shared logic
- Do not assign P0 for implied service failures without explicit statement

## Output
Priority level based on:
- P0 for explicit service failure (a) or (b AND c)
- P1 for deadlines (d) or urgency (f)
- P2/P3 for lower-priority cases
