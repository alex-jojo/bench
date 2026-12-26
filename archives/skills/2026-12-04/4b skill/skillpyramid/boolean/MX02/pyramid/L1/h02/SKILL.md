---
name: MX-mx02-h02
description: |
  Determines email priority based on condition evaluation sequence, delegating to a standardized priority assessment skill.
---

# MX-mx02-h02

## Purpose  
To evaluate email priority using a standardized condition-checking workflow, delegating the core evaluation to a reusable skill.

## When to Use  
- When assessing email urgency based on predefined conditions (a → b AND c → d, e, f → default).  
- When the priority depends on a strict condition evaluation sequence.  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
[reuse skill: Email Priority Evaluation Sequence | when: conditions a → b AND c → d, e, f → default | provides: priority determination]  

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
