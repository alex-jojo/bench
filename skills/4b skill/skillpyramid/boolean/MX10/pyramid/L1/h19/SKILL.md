---
name: MX-mx10-h19
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (`a`), the priority is **P0** regardless of other factors (e.g., customer impact, deadlines, or sender role).  

**Explanation:**  
- **Condition a (service failure)** is explicitly true in this email ("internal processing service has failed").  
- The first condition in the ordered check is `a`, which is true, so the priority is set to **P0**.  
- Other facts (e.g., customer unaffected, workaround available, deadline) are irrelevant here because the priority is determined by the first true condition.  

**Unresolved Alternatives:**  
- If the service failure is not explicitly stated but a workaround is available (`c`), the priority might default to **P3** (but `c` is false here).  
- If the sender is an executive (`e`) or explicitly requests urgent action (`f`), priority would override `a`, but neither applies here.  

**Instance-Specific Guidance:**  
- Always prioritize **P0** if `a` is true, even if other conditions (e.g., deadlines or customer impact) suggest lower priority.  
- Verify that `a` is explicitly stated in the email body.

# MX-mx10-h19

## Purpose
Determine the priority of an email based on the presence of a service failure, delegating to a shared priority evaluation system.

## When to Use
- When an email explicitly reports a service failure (`a`), regardless of other conditions.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
1. [reuse skill: EmailPriorityEvaluator when: a is true provides: priority determination]
2. The shared skill evaluates all conditions in order (a → c → b → d → e → f) and assigns the first true condition's priority (P0, P1, P2, or P3).  
3. If no conditions are met, the default priority (P3) is applied.

## Verification
- Confirm that the reuse reference correctly triggers the shared skill when `a` is true.  
- Validate that the shared skill's ordered condition checks are preserved.  
- Ensure the priority is assigned based on the first true condition in the sequence.

## Constraints / Guardrails
- The reuse reference only activates when `a` is explicitly true.  
- The shared skill's condition order and priority mappings must remain unchanged.  
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
