---
name: mx-mx04-h17
description: |
  When to use mx-mx04-h17.
---

```markdown  
# MX-mx04-h17  

## Purpose  
Determines email priority based on sender status, customer impact, and urgent requests  

## When to Use  
When evaluating email priority according to organizational policy  

## Inputs / Expected Context  
- Sender email header or subject line  
- Email content indicating customer impact (b), urgent request (f), or executive status (e)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If the sender is not an executive:  
- Check if the customer's business is affected (b is true) → set to P0  
- If not, check if the sender explicitly asks for urgent action (f is true) → set to P0  
- If neither b nor f is true, default to P3  

## Verification  
Confirm priority is set to:  
1. P1 when sender is executive (e is true)  
2. P0 when customer is affected (b is true) or urgent request (f is true)  
3. P3 when none of the above conditions apply  

## Constraints / Guardrails  
- Only applies when sender is not an executive  
- Does not override other conditions when multiple facts apply  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level based on sender status, customer impact, and urgent requests
