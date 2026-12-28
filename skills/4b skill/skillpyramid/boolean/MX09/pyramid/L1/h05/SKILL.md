---
name: MX-mx09-h05
description: |
  Evaluates email priority by delegating to the shared condition-checking framework for service failure (a) and other factors.
---

# MX-mx09-h05: Service Failure Priority

## Purpose  
Determine email priority by delegating to the shared condition-checking framework for service failure (a) and other factors.

## When to Use  
- Emails that report a service failure (a) and require priority classification.  
- When the shared condition-checking framework (email-priority-determination) is available.  

## Inputs / Expected Context  
- Boolean flags for:  
  - `a`: Service failure (true/false)  
  - `b`: Customer's business affected (true/false)  
  - `c`: No workaround available (true/false)  
  - `d`: Deadline stated (true/false)  
  - `e`: Sender is an executive (true/false)  
  - `f`: Explicit urgent request (true/false)  

## Workflow  
1. [reuse skill: email-priority-determination | when: a is true | provides: priority P0]  
   - Delegates to the shared condition-checking framework for priority determination.  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f).  
- Validate that the priority aligns with the shared framework's logic.  

## Constraints / Guardrails  
- Delegates to the shared framework only when `a` is true.  
- The shared framework handles all condition evaluation in order.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
