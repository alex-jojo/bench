---
name: MX-mx05-h12
description: |
  Evaluates email priority using a hierarchical assessment of conditions (a-f) and default priority, delegating to the shared hierarchical-priority-assessment skill.
---

# MX-mx05-h12: Executive-Deadline-Service-Failure Priority Assessment

## Purpose  
To determine the priority of an email based on a hierarchical assessment of service failure, deadlines, executive involvement, and urgent requests, leveraging a shared priority evaluation mechanism.

## When to Use  
- When an email reports a service failure (a) and is sent by an executive (e) with a stated deadline (d) or urgent request (f).  
- When the priority determination requires evaluating multiple conditions in a predefined hierarchy.  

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
