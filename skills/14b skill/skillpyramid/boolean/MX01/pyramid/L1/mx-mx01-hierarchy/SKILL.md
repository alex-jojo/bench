---
name: MX-mx01-hierarchy
description: |
  **Hierarchical Email Priority Evaluation Framework**
---

# Hierarchical Email Priority Evaluation Framework  

## Purpose  
Define a structured evaluation process for assigning email priorities (P0-P3) based on ordered condition checks, with higher-priority conditions overriding lower ones.  

## When to Use  
When determining the priority of an email based on predefined conditions (service failure, business impact, deadlines, executive involvement, urgency, etc.).  

## Inputs / Expected Context  
- An email with observable facts: a (service failure), b (business impact), c (workaround availability), d (deadline), e (executive sender), f (urgent request).  
- No prior context beyond the email content.  

## Workflow  
1. **Check for Executive Override (e):**  
   - If e is true, assign **P0** immediately.  
2. **Check for Urgency (f):**  
   - If f is true, assign **P0** if paired with d or a/b/c, else assign **P2**.  
3. **Check for Critical Failure (a + b + c):**  
   - If a, b, and c are all true, assign **P0**.  
4. **Check for Deadline (d):**  
   - If d is true and no higher conditions apply, assign **P1**.  
5. **Check for Workaround Availability (c):**  
   - If c is true and no higher conditions apply, assign **P2**.  
6. **Default:**  
   - If none of the above apply, assign **P3**.  

## Verification  
- Confirm that the first true condition in the ordered list determines the priority.  
- Validate that executive override (e) and urgency (f) take precedence over deadlines (d) and workaround status (c).  

## Constraints / Guardrails  
- Conditions must be evaluated in strict order.  
- Lower-priority conditions (e.g., d, c) cannot override higher-priority ones (e.g., e, f).  
- Default to P3 only when no conditions are met.  

## Output  
A priority label (P0, P1, P2, or P3) determined by the hierarchical evaluation of email conditions.
