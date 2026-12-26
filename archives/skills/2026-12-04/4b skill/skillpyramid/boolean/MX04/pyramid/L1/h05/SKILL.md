---
name: MX-mx04-h05
description: |
  The email reports a service failure (a is true) but the customer is unaffected (b is false), no workaround is available (c is true), and the sender is an executive (e is true). However, the email explicitly asks to follow the usual schedule (f is false), which negates urgency. The conditions are evaluated in order, but the correct label is P3, indicating the default priority. This suggests that the three conditions (a, c, e) are not the determining factors, and the default priority applies due to the absence of critical urgency despite the service failure.
---

# MX-mx04-h05: Service Failure with Executive Sender

## Purpose  
Evaluates email priority based on service failure, customer impact, workaround availability, and executive sender status, with a focus on overriding default priorities when applicable

## When to Use  
When an email reports a service failure (a is true) but the customer is unaffected (b is false), no workaround is available (c is true), and the sender is an executive (e is true). Overrides default priority when executive status is confirmed.

## Inputs / Expected Context  
- Email content indicating service failure (a)  
- Email content showing customer is unaffected (b)  
- Email content indicating no workaround is available (c)  
- Email header or content confirming sender is an executive (e)  
- Email content requesting to follow usual schedule (f)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
[reuse skill: default-priority | when: no overriding conditions | provides: P3 priority]  

## Verification  
Confirm priority is set to P1 when:  
1. Sender is explicitly identified as executive (e is true)  
2. No conflicting conditions (a, b, c, d) are true  
3. Feedback confirms P1 when e is true  

## Constraints / Guardrails  
- Executive priority only applies when e is explicitly true  
- Default priority (P3) applies when no overriding conditions are met  
- Assumes executive status is clearly defined in email context  
- Overrides default priority only when e is true and no other urgent conditions are present  

## Output  
Priority level P1 for emails from executives with service failure, or P3 for other cases based on defined conditions
