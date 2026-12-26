---
name: email-priority-determination-via-condition-hierarchy
description: |
  Evaluate email priority by sequentially checking hierarchical conditions involving service failure, customer impact, workarounds, deadlines, executive senders, and urgency requests.
---

# Email Priority Determination via Condition Hierarchy  

## Purpose  
Determine the urgency priority (P0-P3) of an email by evaluating structured conditions in a predefined order, with the first true condition dictating the outcome.  

## When to Use  
When assessing the urgency of an email based on explicit facts about service status, customer impact, deadlines, sender role, and requested actions.  

## Inputs / Expected Context  
- Email content with explicit mentions of:  
  - Service failure (a)  
  - Customer business impact (b)  
  - Workaround availability (c)  
  - Deadline (d)  
  - Executive sender (e)  
  - Urgent action request (f)  

## Workflow  
1. **Check Conditions a, b, c in order**:  
   - If **(a AND b AND c)** is true → **P0** (highest urgency).  
   - If **(b AND e)** is true → **P1**.  
   - If **(c AND f)** is true → **P2**.  
2. **Check Conditions d, e, f in order**:  
   - If **(d AND e)** is true → **P1**.  
   - If **f** is true → **P0**.  
3. **Default to P3** if no conditions are met.  

## Verification  
Confirm that the first true condition in the hierarchy matches the assigned priority. Validate against explicit rules in the organization’s policy.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).  
- Overrides depend on explicit policy (e.g., **f** alone can trigger **P0**, but **d AND e** may not).  
- Workarounds (¬c) and deadlines (d) interact differently with urgency requests (f).  

## Output  
A priority label (P0-P3) reflecting the email’s urgency based on hierarchical condition evaluation.
