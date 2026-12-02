---
name: MX-mx02-h14
description: |
  Determines email priority by delegating to the Email Priority Evaluation Sequence skill for condition-based prioritization.
---

# MX-mx02-h14

## Purpose  
To assess email priority by leveraging a standardized condition evaluation sequence, ensuring adherence to organizational policy.

## When to Use  
- When evaluating email priority based on a strict condition order (a → b AND c → d, e, f → default).  
- When resolving conflicts between service failures, customer impact, and executive involvement.  

## Inputs / Expected Context  
- A complete email with the following facts:  
  - **a**: Service failure reported.  
  - **b**: Customer's business is affected.  
  - **c**: No workaround is available.  
  - **d**: Deadline stated.  
  - **e**: Sender is an executive.  
  - **f**: Explicit request for urgent or immediate action.  

## Workflow  
1. [reuse skill: Email Priority Evaluation Sequence | when: service failure (a) is true | provides: priority level]  
   - Delegate condition evaluation to the standardized skill.  
2. If the delegated skill returns **P0**, assign **P0**.  
3. If the delegated skill returns **P1**, assign **P1**.  
4. If the delegated skill returns **P2**, assign **P2**.  
5. If the delegated skill returns **P3**, assign **P3**.  

## Verification  
- Confirm the priority by checking the delegated skill's output.  
- Validate against organizational policy, ensuring conditions are evaluated in the correct order.  

## Constraints / Guardrails  
- The reuse reference must strictly follow the condition order (a → b AND c → d, e, f → default).  
- The delegated skill's output overrides local logic.  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated.  

## Output  
- A priority level (P0–P3) determined by the Email Priority Evaluation Sequence skill.
