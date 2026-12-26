---
name: email-priority-hierarchy-abstract-pattern
description: |
  Determine email urgency via hierarchical condition evaluation, where priority is dictated by the first true condition in a structured sequence of service, impact, and urgency factors.
---

# Email Priority Hierarchy Abstract Pattern  

## Purpose  
Define a generalized framework for evaluating email urgency based on a predefined sequence of logical conditions involving service status, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.  

## When to Use  
When implementing or validating email prioritization logic that follows a strict hierarchical evaluation of explicit facts (a-f) to assign urgency labels (P0-P3).  

## Inputs / Expected Context  
- A structured email containing explicit mentions of:  
  - Service failure (a)  
  - Customer business impact (b)  
  - Workaround availability (c)  
  - Deadline (d)  
  - Executive sender (e)  
  - Urgent action request (f)  

## Workflow  
1. **Sequential Condition Evaluation**:  
   - Evaluate conditions **a, b, c** in order. If **(a AND b AND c)** → **P0**.  
   - If **(b AND e)** → **P1**.  
   - If **(c AND f)** → **P2**.  
2. **Secondary Condition Evaluation**:  
   - Evaluate **d, e, f** in order. If **(d AND e)** → **P1**.  
   - If **f** → **P0**.  
3. **Default Priority**:  
   - If no conditions are met, assign **P3**.  

## Verification  
Ensure the first true condition in the hierarchy matches the assigned priority. Validate against explicit policy rules governing condition precedence and overrides.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).  
- Overrides depend on explicit policy (e.g., **f** alone can trigger **P0**, but **d AND e** may not).  
- Lower-priority conditions (e.g., deadlines or sender role) cannot override higher-priority conditions (e.g., service failure + impact) once a condition is matched.  

## Output  
A priority label (P0-P3) derived from the first true condition in the hierarchical evaluation framework.
