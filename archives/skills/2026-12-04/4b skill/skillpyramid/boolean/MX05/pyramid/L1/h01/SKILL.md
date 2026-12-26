---
name: MX-mx05-h01
description: |
  Evaluates email priority based on a hierarchical assessment of six conditions (a-f) and a default priority, delegating to the shared hierarchical-priority-assessment skill.
---

# MX-mx05-h01: Executive Priority Assessment

## Purpose  
To determine the priority of an email when the sender is an executive, delegating to the shared hierarchical-priority-assessment skill for condition evaluation.

## When to Use  
- When assessing the priority of an email from an executive.  
- When the sender's role (e) is a critical factor in priority determination.  

## Inputs / Expected Context  
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").  
- Boolean flags for each of the six conditions (a-f).  
- Default priority level (P3).  

## Workflow  
1. [reuse skill: hierarchical-priority-assessment | when: sender is an executive (e) | provides: hierarchical priority determination]  
2. The shared skill evaluates conditions (a-f) in order and assigns a priority (P0-P3) based on the first true condition.  
3. If no conditions are met, the default priority (P3) is applied.  

## Verification  
- Confirm the priority by cross-checking the email content against the conditions.  
- Validate that the shared skill correctly applies the hierarchical condition order.  

## Constraints / Guardrails  
- The shared skill must evaluate conditions in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) is explicitly handled by the shared skill.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the shared hierarchical-priority-assessment skill.
