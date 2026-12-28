---
name: MX-mx09-h09
description: |
  Evaluates email priority using a structured framework for service failure, customer impact, and urgent requests.
---

# Email Priority Determination for MX-mx09-h09  

## Purpose  
Determine email urgency by delegating to a structured framework that evaluates service failure, customer impact, no workaround, deadline, executive sender, and urgent request conditions.

## When to Use  
- Emails requiring priority classification based on predefined conditions.  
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
[reuse skill: email-priority-determination | when: a, b, c, d, e, f are provided | provides: priority P0-P3]  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f).  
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
