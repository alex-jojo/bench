---
name: mx-mx05-h02
description: |
  Determines email priority using a hierarchical assessment of service failure, business impact, workaround availability, deadlines, executive involvement, and urgent requests.
---

# MX-MX05-H02: Email Priority Determination

## Purpose  
To evaluate the priority of an email based on a predefined hierarchy of conditions, delegating the assessment to a standardized skill.

## When to Use  
- When determining the urgency of an email based on reported issues, business impact, or explicit requests.  
- When prioritizing tasks in a service or support context with defined escalation rules.  

## Inputs / Expected Context  
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").  
- Boolean flags for each of the six conditions (a-f).  
- Default priority level (P3).  

## Workflow  
[reuse skill: hierarchical-priority-assessment | when: email content and conditions are provided | provides: priority level (P0, P1, P2, or P3)]  

## Verification  
- Confirm the priority by cross-checking the email content against the conditions.  
- Validate that the first true condition in the hierarchy is applied.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the first true condition in the hierarchy.
