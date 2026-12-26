---
name: condition-based-priority-determination
description: |
  A high-level skill for evaluating email priority based on a hierarchical assessment of six conditions (a-f) and a default priority.
---

# Condition-Based Priority Determination  

## Purpose  
To systematically determine the priority of an email by delegating to a shared hierarchical assessment of six conditions (a-f) and a default priority.  

## When to Use  
- When assessing the urgency of an email based on reported issues, business impact, or explicit requests.  
- When prioritizing tasks in a service or support context with defined escalation rules.  

## Inputs / Expected Context  
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").  
- Boolean flags for each of the six conditions (a-f).  
- Default priority level (P3).  

## Workflow  
1. [reuse skill: hierarchical-priority-assessment | when: evaluating email priority | provides: priority determination based on conditions]  

## Verification  
- Confirm the priority by cross-checking the email content against the conditions.  
- Validate that the first true condition in the hierarchy is applied.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the first true condition in the hierarchy.
