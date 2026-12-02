---
name: MX-mx04-h14
description: |
  Assigns priority based on service failure, executive status, and other conditions
---

# Email Priority Determination

## Purpose  
Determines email priority based on service failure, executive status, and other conditions

## When to Use  
When evaluating the priority of an email from Yue Lin (COO) with service failure, business impact, or workaround availability

## Inputs / Expected Context  
- Email content indicating service failure (a), business impact (b), or no workaround (c)  
- Sender email header or subject line indicating executive status (e)  
- Email content confirming urgent request (f)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If the email reports a service failure (a), assign P0.  
Else if the customer's business is affected (b), assign P1.  
Else if no workaround is available (c), assign P2.  
Default to P3 if none apply.

## Verification  
Confirm priority is set to:  
1. P1 when sender is executive (e)  
2. P0 when service failure (a) is true  
3. P1 when business is affected (b)  
4. P2 when no workaround (c) is true  
5. P3 when none of the above apply  

## Constraints / Guardrails  
- Executive status (e) takes precedence over other conditions  
- Service failure (a) is the highest priority condition  
- Only applies to emails from Yue Lin (COO) as per context  
- Does not override other conditions when multiple facts apply  

## Output  
Priority level (P0-P3) based on email content and sender status
