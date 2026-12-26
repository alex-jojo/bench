---
name: MX-mx04-h11
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a), customer business is affected (b), or no workaround is available (c), prioritize based on the first true condition. If none apply, default to P3. However, if a deadline (d) or executive (e) is involved, or a request for urgent action (f) is explicitly stated, these override the default. In this case, the email has **c** (no workaround) as true, so priority is **P2**.  

**Instance-specific guidance:**  
- **c (No workaround)** takes precedence over deadlines (d) or executive (e) unless explicitly stated.  
- **d (Deadline)** is only considered if a, b, c are all false.  
- **f (Urgent request)** is not triggered here, as the sender asks to follow the usual schedule.  

**Unresolved alternative:**  
If a deadline (d) and no workaround (c) are both true, the priority might conflict. However, the conditions are evaluated in order, so **c** would override **d**.  

**Label:** P2

# MX-mx04-h11

## Purpose  
Determine email priority based on service failure, business impact, workaround availability, deadlines, executive status, or urgent requests.

## When to Use  
When evaluating email priority for service incidents, customer impact, or urgent requests.

## Inputs / Expected Context  
- Email content indicating service failure (a), business impact (b), or no workaround (c)  
- Email content mentioning deadlines (d) or urgent requests (f)  
- Sender email header or subject line indicating executive status (e)  

## Workflow  
If the email reports a service failure (a), customer business is affected (b), or no workaround is available (c), prioritize based on the first true condition. If none apply, default to P3. However, if a deadline (d) or executive (e) is involved, or a request for urgent action (f) is explicitly stated, these override the default. [reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  

## Verification  
Confirm priority is set to P1 when:  
1. Sender is explicitly identified as executive  
2. No conflicting conditions (a, b, c, d) are true  
3. Feedback confirms P1 when e is true  

## Constraints / Guardrails  
- Only applies when e is explicitly true  
- Does not override other conditions when multiple facts apply  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level based on email content, with executive status overriding other conditions to set P1.
