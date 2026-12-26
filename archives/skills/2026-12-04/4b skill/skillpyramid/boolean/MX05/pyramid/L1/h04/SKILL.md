---
name: MX-mx05-h04
description: |
  Determines email priority using a hierarchical assessment of conditions, delegating to the hierarchical-priority-assessment skill for systematic evaluation.
---

# MX-mx05-h04: Email Priority Determination

## Purpose  
To evaluate email priority by delegating to a structured hierarchical assessment of conditions.

## When to Use  
- When determining the priority of an email based on reported issues, deadlines, or business impact.  
- When leveraging a reusable, systematic evaluation of email urgency factors.

## Inputs / Expected Context  
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").  
- Boolean flags for each of the six conditions (a-f).  
- Default priority level (P3).  

## Workflow  
[reuse skill: hierarchical-priority-assessment | when: email content includes factual claims | provides: systematic priority determination]  

## Verification  
- Confirm the priority by cross-checking the email content against the hierarchical skill's conditions.  
- Validate that the first true condition in the hierarchy is applied.  

## Constraints / Guardrails  
- The hierarchical-priority-assessment skill must be evaluated in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the first true condition in the hierarchy.
