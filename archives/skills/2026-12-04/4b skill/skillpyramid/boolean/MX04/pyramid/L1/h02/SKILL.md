---
name: MX-mx04-h02
description: |
  Evaluates email priority based on service failure (a), executive sender (e), and other conditions, with executive status overriding other rules
---

# MX-mx04-h02

## Purpose  
Determines email priority based on service failure (a), executive sender (e), and other conditions, with executive status overriding other rules  

## When to Use  
When the email reports a service failure (a), the sender is an executive (e), or other conditions (b, c, d) apply  

## Inputs / Expected Context  
- Email content indicating service failure (a)  
- Sender email header or subject line indicating executive status (e)  
- Email content indicating business impact (b) or no workaround (c)  
- Email content stating a deadline (d)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If the sender is not an executive:  
[reuse skill: MX-mx04-h01 | when: service failure (a) | provides: P0 priority]  
If a is false:  
Check if business is affected (b) or no workaround (c) → priority P1  
If no deadline (d) is stated → priority P2  
If deadline (d) is stated → priority P0  

## Verification  
Confirm priority is set to:  
1. P1 when sender is executive (e)  
2. P0 when service failure (a) is true and e is false  
3. P1 when business is affected (b) or no workaround (c) and a is false  
4. P2 when deadline (d) is not stated and a is false  

## Constraints / Guardrails  
- Executive status (e) takes precedence over all other conditions  
- Only applies when e is explicitly true in email context  
- Assumes service failure (a) is clearly stated in email content  
- Does not override e when multiple facts apply  

## Output  
Priority level (P0, P1, P2, P3) based on email content and sender status
