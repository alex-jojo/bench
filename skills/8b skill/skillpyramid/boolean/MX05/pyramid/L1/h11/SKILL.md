---
name: mx-mx05-h11
description: |
  Evaluates email priority with service failure (a) as a P0 trigger, delegating condition checks to reusable components.
---

# Email Priority Evaluation with Service Failure Check

## Purpose
Determines email priority by first checking for service failure (a) using a reusable component, then evaluating other conditions.

## When to Use
When assessing email priority and a service failure (a) is explicitly reported, or other conditions (b, c, d, e, f) need evaluation.

## Inputs / Expected Context
- Email content containing explicit mention of service failure (a) or other priority conditions (b, c, d, e, f)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) is explicitly stated | provides: P0 priority assignment]
2. If service failure (a) is confirmed, assign P0 priority and skip further evaluation.
3. If no service failure, evaluate other conditions:  
   - Check if sender is executive (e)  
   - Check for deadline (d)  
   - Check if urgent request (f)  
   - Assess business impact (b) or workaround availability (c)  
4. Assign final priority based on highest-priority condition.

## Verification
Confirm service failure (a) is checked via the reusable component, and other conditions are evaluated sequentially. Priority should reflect the highest applicable condition.

## Constraints / Guardrails
- Prioritizes service failure (a) as the highest condition when explicitly reported.  
- Other conditions (b, c, d, e, f) are evaluated only if a is false.  
- Reuse reference ensures consistent handling of service failure checks across skills.

## Output
Priority level (P0, P1, P2, or P3) based on the highest applicable condition.
