---
name: MX-mx05-h13
description: |
  Determines email priority using a hierarchical assessment of conditions and default, delegating to a canonical priority evaluation skill.
---

# MX-mx05-h13: Email Priority Determination

## Purpose  
To evaluate email priority based on a structured hierarchy of conditions and default, leveraging a reusable priority assessment skill.

## When to Use  
- When assessing email urgency based on service failures, business impact, deadlines, executive involvement, or urgent requests.  
- When prioritizing support tasks with defined escalation rules.  

## Inputs / Expected Context  
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").  
- Boolean flags for conditions a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request).  
- Default priority level (P3).  

## Workflow  
1. [reuse skill: hierarchical-priority-assessment | when: conditions a-f are evaluated | provides: priority determination]  
   - Delegates priority calculation to the canonical skill, which evaluates conditions in order: a → b → c → d → e → f.  
   - Default priority is P3 if no conditions are met.  

## Verification  
- Confirm the priority by cross-checking the email content against the conditions and the reused skill's logic.  
- Validate that the first true condition in the hierarchy is applied.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the first true condition in the hierarchy.
