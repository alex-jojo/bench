---
name: MX-mx04-h09
description: |
  Assigns priority based on service failure, business impact, and executive status
---

# MX-mx04-h09: Priority Assignment for Service Failure

## Purpose
Determines email priority based on service failure, business impact, and executive status

## When to Use
- When an email reports a service failure (a)
- When the customer's business is affected (b)
- When the sender is an executive (e)
- When the sender does not request urgent action (f is false)

## Inputs / Expected Context
- Email content indicating service failure (a)
- Email content showing business impact (b)
- Email header/subject indicating executive status (e)
- Email content indicating no urgent action request (f is false)

## Workflow
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If the email reports a service failure (a) and the customer's business is affected (b), and the sender does not request urgent action (f is false), the priority is **P1**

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
