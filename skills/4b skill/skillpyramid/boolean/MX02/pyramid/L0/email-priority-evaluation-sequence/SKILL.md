---
name: Email Priority Evaluation Sequence
description: |
  A concrete atomic capability for evaluating email priorities by strictly following the condition order (a → b AND c → d, e, f → default) and mapping to priority levels.
---

# Email Priority Evaluation Sequence  

## Purpose  
To systematically evaluate email priority by checking conditions in a strict sequence, ensuring the first true condition dictates the priority level.  

## When to Use  
- When determining priority based on a predefined condition order.  
- When the priority depends on the first true condition in the sequence (a → b AND c → d, e, f → default).  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
1. **Check Condition a (Service Failure)**:  
   - If **a** is true, assign **P0**.  
2. **Check Condition b AND c (Customer Affected + No Workaround)**:  
   - If **b** is true and **c** is true, assign **P1**.  
3. **Check Condition d, e, or f (Deadline, Executive, Urgent Request)**:  
   - If **d**, **e**, or **f** is true, assign **P2**.  
4. **Default (P3)**:  
   - If none of the above conditions are true, assign **P3**.  

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
