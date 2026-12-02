---
name: MX-mx04-h04
description: |
  Determines priority based on deadline, urgent request, and executive sender status
---

# MX-mx04-h04: Priority Determination

## Purpose  
Assigns priority based on deadline, urgent request, and executive sender status

## When to Use  
When the email contains a deadline (d) and the sender asks for urgent action (f), and the three conditions (a, b, c) are false

## Inputs / Expected Context  
- Deadline information in email content  
- Urgent request confirmation in email body  
- Sender email header or subject line  
- Email content confirming executive role (e.g., "From: COO")  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
[reuse skill: MX-mx04-h04 | when: deadline and urgent request | provides: P0]

## Verification  
Confirm priority is set to:  
1. P1 when sender is identified as executive (e is true)  
2. P0 when deadline (d) and urgent request (f) are true, and conditions (a, b, c) are false  
3. Default priority when neither e nor d/f conditions apply  

## Constraints / Guardrails  
- Executive status (e) takes precedence over deadline/urgent request (d/f)  
- Only applies when e is explicitly true and no conflicting conditions (a, b, c) are present  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level P1 for emails from executives, or P0 for emails with deadline and urgent request when no executive status is present
