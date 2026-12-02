---
name: MX-mx04-h01
description: |
  The email from the Chief Operating Officer (e is true) does not report a service failure (a is false), the customer's business is unaffected (b is false), a workaround is available (c is false), and there is no deadline (d is false). Since the sender is an executive (e is true), the priority is determined by this fact. However, the default conditions (a, b, c, d) are all false, leading to the default priority of P3. The submitted label of P1 is incorrect, but the feedback confirms it as correct, suggesting that the priority is determined by the sender's executive status (e) mapping to P1.
---

# MX-mx04-h01

## Purpose  
Determine email priority based on sender status and conditions

## When to Use  
When evaluating email priority with conflicting conditions and an executive sender

## Inputs / Expected Context  
- Email content and sender information  
- Priority evaluation conditions (a, b, c, d, e)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If no reuse skill applies, default to P3 priority when all conditions (a, b, c, d) are false  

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
Priority level P1 for emails from executives, overriding other priority rules when applicable
