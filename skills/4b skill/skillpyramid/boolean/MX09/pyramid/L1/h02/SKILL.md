---
name: MX-mx09-h02
description: |
  Evaluates email priority using a reusable framework for condition-based classification.
---

# Email Priority Determination for MX-mx09-h02  

## Purpose  
Delegate email priority evaluation to a standardized framework that checks conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f).  

## When to Use  
- Emails requiring classification based on service failure, customer impact, deadlines, or urgent requests.  
- When conditions (a, b, c, d, e, f) are explicitly stated.  

## Inputs / Expected Context  
- Boolean flags for:  
  - `a`: Service failure (true/false)  
  - `b`: Customer's business affected (true/false)  
  - `c`: No workaround available (true/false)  
  - `d`: Deadline stated (true/false)  
  - `e`: Sender is an executive (true/false)  
  - `f`: Explicit urgent request (true/false)  

## Workflow  
[reuse skill: email-priority-determination | when: a, b, c, d, e, or f are true | provides: priority P0/P1/P2/P3]  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f) is applied.  
- Validate that the priority aligns with the framework's logic.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
