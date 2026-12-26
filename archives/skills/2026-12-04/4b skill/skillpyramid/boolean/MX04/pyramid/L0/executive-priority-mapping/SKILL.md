---
name: executive-priority-mapping
description: |
  Assigns P1 priority when the sender is an executive, overriding other conditions
---

# Executive Priority Mapping  

## Purpose  
Maps executive sender status (e) to priority level P1, overriding other conditions  

## When to Use  
When the email's sender is identified as an executive (e is true)  

## Inputs / Expected Context  
- Sender email header or subject line indicating executive status  
- Email content confirming executive role (e.g., "From: COO")  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  

## Verification  
Confirm priority is set to P1 when:  
1. Sender is explicitly identified as executive  
2. No conflicting conditions (a, b, c, d) are true  
3. Feedback confirms P1 when e is true  

## Constraints / Guardrails  
- Only applies when e is explicitly true  
- Does not override other conditions when multiple facts apply  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level P1 for emails from executives, overriding other priority rules
