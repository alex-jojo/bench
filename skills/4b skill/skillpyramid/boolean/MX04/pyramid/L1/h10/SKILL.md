---
name: MX-mx04-h10
description: |
  Evaluates email priority based on service failure, customer impact, and executive sender status
---

# MX-mx04-h10: Service Failure Priority Assessment

## Purpose  
Determines email priority based on service failure, customer impact, and executive sender status

## When to Use  
When an email reports a service failure (a), customer business is affected (b), or no workaround is available (c), and the sender is an executive (e)

## Inputs / Expected Context  
- Email content indicating service failure (a)  
- Email content indicating customer business impact (b)  
- Email content indicating no workaround (c)  
- Email header or subject line indicating executive status (e)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
[reuse skill: service-failure-priority | when: service failure (a) | provides: P0 priority]  
[reuse skill: customer-impact-priority | when: customer business affected (b) | provides: P1 priority]  
[reuse skill: no-workaround-priority | when: no workaround available (c) | provides: P1 priority]  

## Verification  
Confirm priority is set to:  
1. P1 when sender is executive (e)  
2. P0 when service failure (a) is true and e is false  
3. P1 when customer business is affected (b) or no workaround (c) is true and e is false  
4. P3 when none of the above conditions are met  

## Constraints / Guardrails  
- Executive status (e) takes precedence over other conditions  
- Only applies when e is explicitly true  
- Does not override other conditions when multiple facts apply  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level (P0, P1, P2, or P3) based on email content and sender status
