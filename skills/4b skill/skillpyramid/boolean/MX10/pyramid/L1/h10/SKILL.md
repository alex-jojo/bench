---
name: MX-mx10-h10
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a), the priority is P0. If the service failure is reported but the customer is unaffected and a workaround is available, the priority is P1. If a deadline is mentioned (d) or the sender is an executive (e) or explicitly asks for urgent action (f), the priority is P2. If none of the above, default to P3.  

**Analysis:**  
The email reports a service failure (a = true), triggering **P0**. Despite the customer being unaffected (b = false) and a workaround available (c = false), the service failure alone meets the first condition. The deadline (d = true) and executive sender (e = true) are secondary factors, but the priority is determined by the first true condition.  

**Unresolved Alternative:**  
If a service failure is reported but the customer is unaffected, could the priority still be P0? The policy prioritizes service failures (a) over other factors, so this case aligns with P0.  

**Instance-Specific Guidance:**  
Always check for service failure (a) first. If true, assign P0 regardless of other factors.

# MX-mx10-h10

## Purpose
Determine the priority of an email by delegating to a standardized evaluator for condition-based prioritization.

## When to Use
- When evaluating email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: conditions a, c, b, d, e, f | provides: priority determination]

## Verification
- Confirm conditions are evaluated in the specified order (a → c → b → d → e → f).
- Ensure priority is assigned based on the first true condition.
- Validate default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
