---
name: hierarchical-priority-assessment
description: |
  Evaluates email priority based on a hierarchical assessment of six conditions (a-f) and a default priority.
---

# Hierarchical Priority Assessment  

## Purpose  
To systematically determine the priority of an email by evaluating a predefined hierarchy of conditions.  

## When to Use  
- When assessing the urgency of an email based on reported issues, business impact, or explicit requests.  
- When prioritizing tasks in a service or support context with defined escalation rules.  

## Inputs / Expected Context  
- Email content with factual claims (e.g., "service failure," "deadline," "urgent request").  
- Boolean flags for each of the six conditions (a-f).  
- Default priority level (P3).  

## Workflow  
1. **Check condition a (service failure)**: If true, assign **P0**.  
2. **Else check condition b (customer's business affected)**: If true, assign **P1**.  
3. **Else check condition c (no workaround available)**: If true, assign **P2**.  
4. **Else check condition d (deadline)**: If true, assign **P1**.  
5. **Else check condition e (executive sender)**: If true, assign **P1**.  
6. **Else check condition f (urgent request)**: If true, assign **P0**.  
7. **Default**: Assign **P3** if none of the above conditions are true.  

## Verification  
- Confirm the priority by cross-checking the email content against the conditions.  
- Validate that the first true condition in the hierarchy is applied.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- The default (P3) applies only if no conditions are met.  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the first true condition in the hierarchy.
