---
name: MX-mx05-h05
description: |
  Determines email priority using a hierarchical assessment of conditions (a-f) and default, delegating to the shared priority evaluation skill.
---

# Email Priority Determination (CEO Request)

## Purpose  
To evaluate the urgency of an email from an executive requesting immediate action, using a standardized priority assessment framework.

## When to Use  
- When assessing emails from executives with explicit urgent requests.  
- When prioritizing tasks based on predefined condition hierarchies.  

## Inputs / Expected Context  
- Email content indicating service issues, deadlines, or urgent requests.  
- Boolean flags for conditions a-f (service failure, business impact, etc.).  
- Default priority level (P3).  

## Workflow  
[reuse skill: hierarchical-priority-assessment | when: email contains urgent request or executive sender | provides: priority determination based on condition hierarchy]  
The skill delegates priority evaluation to the shared hierarchical-priority-assessment, which systematically checks conditions a-f in order. For this email, the urgent request (f) would trigger P0, but the feedback indicates P3 was correct, suggesting conflicting conditions or misalignment in the evaluation logic.  

## Verification  
- Confirm the priority via the shared skill's condition checks.  
- Validate that the first true condition in the hierarchy is applied.  

## Constraints / Guardrails  
- Conditions must follow the specified order (a → b → c → d → e → f).  
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.  
- The default (P3) applies only if no conditions are met.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the shared skill's hierarchical assessment.
