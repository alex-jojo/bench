---
name: Email Priority Determination Based on Condition Evaluation Order
description: |
  A high-level skill that abstracts the process of determining email priority by evaluating conditions in a specific order, leveraging a lower-level atomic capability for priority calculation.
---

# Email Priority Determination  

## Purpose  
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first.  

## When to Use  
- When an email requires priority classification based on specific criteria (service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests).  
- When the priority is determined by evaluating conditions in a strict sequence, with the first true condition overriding subsequent ones.  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  
- The organizational policy defining the priority mapping (P0–P3).  

## Workflow  
[reuse skill: Email Priority Evaluation Sequence | when: evaluating email priority | provides: priority level]

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
