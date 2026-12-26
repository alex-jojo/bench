---
name: MX-mx04-h20
description: |
  Determines email priority based on service failure, customer impact, and executive sender status
---

# Email Priority Determination

## Purpose  
Assesses email priority using service failure, customer impact, and executive sender status

## When to Use  
When evaluating email priority based on service status, customer impact, and sender authority

## Inputs / Expected Context  
- Email content indicating service status (a, b, c)  
- Email content mentioning deadlines (d)  
- Email sender information (e)  
- Email content requesting urgent action (f)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
[reuse skill: MX-mx04-h20-conditions | when: no workaround available (c) | provides: P2 priority]  
[reuse skill: MX-mx04-h20-conditions | when: deadline (d) or urgent request (f) | provides: P0 priority]  
[reuse skill: MX-mx04-h20-conditions | when: service failure (a) or customer impact (b) | provides: P1 priority]  

## Verification  
Confirm priority is set to:  
1. P1 when sender is executive (e)  
2. P2 when no workaround available (c) and e is false  
3. P0 when deadline (d) or urgent request (f) is true and e is false  
4. P1 when service failure (a) or customer impact (b) is true and e is false  

## Constraints / Guardrails  
- Executive status (e) takes precedence over other conditions  
- Deadlines (d) and urgent requests (f) escalate priority to P0 when e is false  
- Service failure (a) and customer impact (b) map to P1 when e is false  
- No workaround (c) maps to P2 when e is false  

## Output  
Priority level (P0-P3) based on email content and sender status
