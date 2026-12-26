---
name: MX-mx05-h08
description: |
  Delegates priority determination to the hierarchical-priority-assessment skill when an email reports a service failure and the customer's business is affected.
---

# MX-mx05-h08: Service Failure with Business Impact

## Purpose  
To determine the priority of an email reporting a service failure with business impact by delegating to a standardized assessment framework.

## When to Use  
- When an email reports a service failure (a) and the customer's business is affected (b).  
- When the priority assessment requires evaluating multiple conditions (a-f) in a structured hierarchy.

## Inputs / Expected Context  
- Email content indicating service failure and business impact.  
- Boolean flags for all six conditions (a-f) from the hierarchical assessment framework.  
- Default priority level (P3) if no conditions are met.

## Workflow  
[reuse skill: hierarchical-priority-assessment | when: email reports service failure (a) and business impact (b) | provides: priority determination based on condition hierarchy]  

## Verification  
- Confirm the priority by cross-checking the email content against the hierarchical conditions.  
- Validate that the first true condition in the hierarchy is applied.

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.

## Output  
A priority level (P0, P1, P2, or P3) determined by the first true condition in the hierarchy.
