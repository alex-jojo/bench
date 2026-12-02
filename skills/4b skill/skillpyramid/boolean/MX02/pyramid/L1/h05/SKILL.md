---
name: MX-mx02-h05
description: |
  Determines email priority by delegating to a shared evaluation sequence, ensuring conditions are checked in strict order.
---

# MX-mx02-h05

## Purpose  
To determine email priority by delegating to a shared evaluation sequence, ensuring conditions are checked in strict order.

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
[reuse skill: Email Priority Evaluation Sequence | when: a is true | provides: priority level]  
[reuse skill: Email Priority Evaluation Sequence | when: b AND c are true | provides: priority level]  
[reuse skill: Email Priority Evaluation Sequence | when: d OR e OR f are true | provides: priority level]  
[reuse skill: Email Priority Evaluation Sequence | when: none of the above | provides: priority level]  

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
