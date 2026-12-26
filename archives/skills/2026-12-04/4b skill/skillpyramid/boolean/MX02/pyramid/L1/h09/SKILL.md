---
name: MX-mx02-h09
description: |
  Evaluates email priority based on organizational conditions, delegating to the Email Priority Evaluation Sequence for systematic condition checking.
---

# MX-mx02-h09

## Purpose  
To determine email priority by systematically applying organizational conditions, leveraging the Email Priority Evaluation Sequence for condition validation.

## When to Use  
- When assessing email priority using the defined condition order (a → b AND c → d, e, f → default).  
- When the priority depends on the first true condition in the evaluation sequence.  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
1. [reuse skill: Email Priority Evaluation Sequence | when: checking conditions in order | provides: priority determination]  
   - Delegates to the Email Priority Evaluation Sequence to evaluate conditions in the strict order: a → b AND c → d, e, f → default.  
2. Assigns the priority level (P0–P3) based on the first true condition in the sequence.  
3. If no condition is met, defaults to P3 as per organizational policy.  

## Verification  
- Confirm the priority by checking the first true condition in the evaluation sequence.  
- Validate against organizational policy and example cases (e.g., executive involvement or urgent requests do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
