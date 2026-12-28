---
name: MX-mx09-h01
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: email-priority-determination | when: sender is executive (e) or urgent request (f) | provides: priority evaluation based on conditions a, d, c, b, e/f, or default]

**Instance-Specific Guidance:**  
- **Executive sender (e):** Always elevates priority to **P0** unless overridden by a deadline (d) or urgent request (f).  
- **No deadline (d) or urgent request (f):** Default to **P3** unless overridden by other factors.  

**Unresolved Alternative:**  
If the sender is an executive (e) but the email lacks explicit urgency (e.g., no deadline or urgent request), the priority could still be **P0** based on the sender's role, but this is not definitively ruled out by the conditions.  

**Supporting Trajectory ID:** H01.  

# MX-mx09-h01  

## Purpose  
Evaluate email urgency using the shared priority determination framework, prioritizing executive status (e) and urgent requests (f) as per the standardized conditions.  

## When to Use  
- Emails requiring urgent priority classification.  
- When conditions (a, b, c, d, e, f) are explicitly stated.  

## Inputs / Expected Context  
- Boolean flags for:  
  - `a`: Service failure (true/false)  
  - `b`: Customer's business affected (true/false)  
  - `c`: No workaround available (true/false)  
  - `d`: Deadline stated (true/false)  
  - `e`: Sender is an executive (true/false)  
  - `f`: Explicit urgent request (true/false)  

## Workflow  
1. [reuse skill: email-priority-determination | when: a is true | provides: priority P0]  
2. [reuse skill: email-priority-determination | when: d is true | provides: priority P0]  
3. [reuse skill: email-priority-determination | when: c is true | provides: priority P2]  
4. [reuse skill: email-priority-determination | when: b is true | provides: priority P1]  
5. [reuse skill: email-priority-determination | when: e or f is true | provides: priority P0 or P3]  
6. [reuse skill: email-priority-determination | when: none of the above | provides: priority P3]  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f).  
- Validate that the priority aligns with the first applicable condition.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
