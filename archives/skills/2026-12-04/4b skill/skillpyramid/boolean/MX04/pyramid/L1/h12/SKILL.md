---
name: MX-mx04-h12
description: |
  Correctly assigns priority based on service failure, workaround availability, and executive status
---

# MX-mx04-h12: Email Priority Determination

## Purpose  
Determines the correct priority for emails based on service failure, workaround availability, and executive status

## When to Use  
When evaluating email priority according to the organization's policy, particularly when the sender is an executive

## Inputs / Expected Context  
- Email content indicating service failure (a)  
- Email content indicating customer business impact (b)  
- Email content stating no workaround is available (c)  
- Sender email header or subject line indicating executive status (e)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If the email reports a service failure (a) → P0  
If the customer's business is affected (b) → P1  
If no workaround is available (c) → P2  
Else → P3  

## Verification  
Confirm priority is set correctly based on:  
1. Service failure (a) → P0  
2. Customer business impact (b) → P1  
3. No workaround available (c) → P2  
4. Executive status (e) → P1 (overrides all other conditions)  
5. Default (no conditions met) → P3  

## Constraints / Guardrails  
- Executive status (e) overrides all other conditions  
- Only applies when e is explicitly true  
- Assumes executive status is clearly defined in email context  
- Does not override other conditions when multiple facts apply  

## Output  
Priority level assigned based on email content and sender status, with executive status overriding all other conditions
