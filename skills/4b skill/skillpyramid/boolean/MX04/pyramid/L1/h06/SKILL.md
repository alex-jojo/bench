---
name: MX-mx04-h06
description: |
  Determines email priority based on service failure, customer impact, workaround availability, and executive sender status
---

# Email Priority Determination

## Purpose  
Evaluates email priority based on service failure, customer impact, workaround availability, and executive sender status

## When to Use  
When assessing the priority of an email based on the defined conditions

## Inputs / Expected Context  
- Email content indicating service failure (a), customer business impact (b), or no workaround (c)  
- Deadline information (d)  
- Sender status (e: executive)  
- Urgent request (f)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If sender is not an executive:  
[reuse skill: MX-mx04-h06 | when: service failure | provides: P0 priority]  
If service failure (a) is true:  
  Set priority to P0  
Else if customer's business is affected (b) is true:  
  Set priority to P1  
Else if no workaround is available (c) is true:  
  Set priority to P2  
Else:  
  Set priority to P3  

## Verification  
Confirm priority is set to:  
1. P1 when sender is executive (e is true)  
2. P0 when service failure (a) is true  
3. P1 when customer's business is affected (b) is true  
4. P2 when no workaround is available (c) is true  
5. P3 when none of the above conditions apply  

## Constraints / Guardrails  
- Executive status (e) takes precedence over other conditions  
- Service failure (a) always overrides other conditions  
- Deadline (d) and urgent request (f) do not directly influence priority calculation  
- Assumes email content accurately reflects all relevant conditions  

## Output  
Priority level (P0-P3) based on email content and sender status
