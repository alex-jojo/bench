---
name: MX-mx05-h19
description: |
  Evaluates email priority based on hierarchical assessment of conditions (a-f) and default priority, leveraging the hierarchical-priority-assessment skill for systematic evaluation.
---

# MX-mx05-h19: Executive Email Priority Assessment

## Purpose  
To determine the priority of an email from an executive by delegating to a standardized hierarchical assessment of service failure, business impact, and other conditions.

## When to Use  
- When evaluating emails from executives (e) with claims about service failures (a), business impact (b), deadlines (d), or urgent requests (f).  
- When the email includes a workaround (c) or other contextual factors that may influence urgency.  

## Inputs / Expected Context  
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").  
- Boolean flags for conditions a-f (service failure, business impact, workaround, deadline, executive sender, urgent request).  

## Workflow  
[reuse skill: hierarchical-priority-assessment when: email contains conditions a-f and executive sender (e) | provides: priority level (P0-P3)]  
The skill delegates to the hierarchical-priority-assessment skill, which evaluates the email’s conditions in order (a → b → c → d → e → f) and applies the default priority (P3) if none are met.  

## Verification  
- Confirm the priority by cross-checking the email content against the conditions.  
- Validate that the hierarchical-priority-assessment skill correctly applies the first true condition in the hierarchy.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the hierarchical-priority-assessment skill based on the email’s conditions.
