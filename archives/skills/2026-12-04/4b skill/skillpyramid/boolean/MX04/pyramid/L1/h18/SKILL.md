---
name: MX-mx04-h18
description: |
  Determines email priority based on service failure, business impact, and executive sender status
---

# Email Priority Determination

## Purpose  
Evaluates email priority using organizational policy conditions, with executive sender status overriding other factors

## When to Use  
When assessing email priority based on service failure, business impact, deadlines, workarounds, and sender status

## Inputs / Expected Context  
- Email content indicating service failure (a)  
- Email content showing business impact (b)  
- Email content containing deadlines (d)  
- Email content indicating no workaround (c)  
- Sender email header or subject line indicating executive status (e)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
[reuse skill: MX-mx04-h18-base | when: no executive status | provides: P0 priority]  

## Verification  
Confirm priority is set to:  
1. P1 when sender is executive (e is true)  
2. P0 when service failure (a) and business impact (b) are true  
3. P0 when deadline (d) and no workaround (c) are true but service failure is present  
4. P0 when no conflicting conditions (a, b, c, d) are true  

## Constraints / Guardrails  
- Executive status (e) takes precedence over all other conditions  
- Only applies when e is explicitly true  
- Does not override other conditions when multiple facts apply  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level P1 for emails from executives, otherwise P0 when service failure and business impact are present
