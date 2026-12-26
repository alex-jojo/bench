---
name: MX-mx04-h08
description: |
  Determines email priority based on conditions, with executive status overriding other factors
---

# Email Priority Determination

## Purpose  
Evaluates email priority based on specific conditions, with executive sender status overriding other factors

## When to Use  
When assessing the priority of an email based on its content and sender information

## Inputs / Expected Context  
- Email content indicating service failure (a), business impact (b), or deadline (d)  
- Sender email header or subject line indicating executive status (e)  
- Availability of workaround (c)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If no executive status (e is false):  
1. Check if service failure (a) is true → P0  
2. Check if business is affected (b) is true → P0  
3. Check if no workaround available (c) is true → P2  
4. Check if deadline (d) is true → P0  
5. Default to P3  

## Verification  
Confirm priority is set correctly through:  
1. Executive status check (e) triggers P1 override  
2. Condition order evaluation (a → b → c → d) for non-executive cases  
3. Feedback confirming P1 when e is true  

## Constraints / Guardrails  
- Executive status override only applies when e is explicitly true  
- Condition order must be strictly followed for non-executive cases  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level (P0-P3) based on email content and sender status, with executive status overriding other factors
