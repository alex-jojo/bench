---
name: MX-mx05-h07
description: |
  Determines email priority using a hierarchical assessment of service failure, business impact, workaround availability, deadlines, executive involvement, and urgent requests.
---

# MX-mx05-h07: Email Priority Determination

## Purpose  
To evaluate the priority of an email based on a structured hierarchy of conditions, delegating to a shared priority assessment skill.

## When to Use  
- When assessing email urgency through predefined conditions (service failure, business impact, workaround, deadline, executive involvement, urgent request).  
- When leveraging a shared, reusable priority assessment mechanism for consistent prioritization.

## Inputs / Expected Context  
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").  
- Boolean flags for each of the six conditions (a-f).  
- Default priority level (P3).  

## Workflow  
[reuse skill: hierarchical-priority-assessment | when: conditions a-f are evaluated | provides: priority level]  

## Verification  
- Confirm the priority by cross-checking the email content against the conditions.  
- Validate that the first true condition in the hierarchy is applied.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the first true condition in the hierarchy.
