---
name: MX-mx02-h10
description: |
  Determines email priority by evaluating conditions in a strict sequence, delegating to the Email Priority Evaluation Sequence for condition checks.
---

# MX-mx02-h10

## Purpose  
To assess email priority by delegating condition evaluation to a standardized, reusable process.

## When to Use  
- When an email contains a deadline (d) and an urgent request (f).  
- When priority depends on a strict condition evaluation sequence (a → b AND c → d, e, f → default).  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
1. [reuse skill: Email Priority Evaluation Sequence | when: conditions are evaluated | provides: priority determination]  
2. The shared skill checks conditions in order (a → b AND c → d, e, f → default) and assigns priority levels (P0–P3).  
3. The result is used to determine the email's priority.  

## Verification  
- Confirm the priority by checking the first true condition in the evaluation sequence.  
- Validate against organizational policy and example cases (e.g., urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
