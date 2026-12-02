---
name: MX-mx04-h07
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a), the customer's business is affected (b), or no workaround is available (c), prioritize **P0**. Otherwise, if the executive sender (e) is present, [reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]. Else if a deadline (d) is present, prioritize **P1**. If the sender explicitly asks for urgent action (f), prioritize **P2**. Otherwise, default to **P3**.  

**Unresolved Alternatives:**  
- The conditions for **P1** (d or e) could overlap with **P0** if multiple facts apply.  
- The priority of **P2** (f) might conflict with **P1** if both d/e and f are true.  
- The example (H07) confirms that **c** (no workaround) alone triggers **P0**, but other combinations (e.g., d + f) would require further clarification.  

**Instance-Specific Guidance:**  
- In H07, **c** (no workaround) is explicitly true, leading to **P0**.  
- If a deadline (d) is stated without an urgent request (f), prioritize **P1**.  
- If both **d** and **f** are true, prioritize **P2** (as per the third condition).

# MX-mx04-h07  

## Purpose  
Determines email priority based on service failure, business impact, workaround availability, deadlines, and executive sender status  

## When to Use  
When evaluating email priority for service-related communications  

## Inputs / Expected Context  
- Email content indicating service failure (a), business impact (b), or no workaround (c)  
- Deadline information (d)  
- Sender's role (e: executive)  
- Urgent request (f)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If a, b, or c are true:  
- [reuse skill: priority-p0 | when: a/b/c | provides: P0 priority]  
Else if d is true:  
- [reuse skill: priority-p1 | when: deadline | provides: P1 priority]  
Else if f is true:  
- [reuse skill: priority-p2 | when: urgent request | provides: P2 priority]  
Else:  
- [reuse skill: priority-p3 | when: no conditions | provides: P3 priority]  

## Verification  
Confirm priority is set to:  
1. **P0** when a, b, or c are true  
2. **P1** when e is true (via reuse skill) or d is true  
3. **P2** when f is true  
4. **P3** when none of the above conditions apply  

## Constraints / Guardrails  
- Only applies when e is explicitly true and no conflicting conditions (a, b, c, d, f) are present  
- Does not override other conditions when multiple facts apply  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level (P0-P3) for emails based on service-related content and sender status
