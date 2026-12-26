---
name: MX-mx02-h03
description: |
  Determines email priority by delegating to the Email Priority Evaluation Sequence for condition-based priority assignment.
---

# MX-mx02-h03  

## Purpose  
To evaluate email priority using the standardized condition sequence, delegating to the Email Priority Evaluation Sequence for consistent and repeatable results.  

## When to Use  
- When assessing email priority based on the strict condition order (a → b AND c → d, e, f → default).  
- When the priority depends on organizational policy-defined conditions.  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
1. [reuse skill: Email Priority Evaluation Sequence | when: evaluating priority | provides: priority level]  
   - Delegates to the standardized evaluation sequence for condition-based priority assignment.  
2. The sequence evaluates conditions in order:  
   - **a** (service failure): Assigns **P0**.  
   - **b AND c** (customer affected + no workaround): Assigns **P1**.  
   - **d, e, or f** (deadline, executive, urgent request): Assigns **P2**.  
   - Default (**P3**): If none of the conditions are true.  

## Verification  
- Confirm the priority by checking the first true condition in the sequence (a → b AND c → d, e, f → default).  
- Validate against organizational policy and example cases (e.g., executive involvement or urgent requests do not override conditions unless explicitly stated).  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).  
- The default (P3) applies only when none of the conditions are true.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  

## Output  
- A priority level (P0–P3) determined by the first true condition in the evaluation sequence.
