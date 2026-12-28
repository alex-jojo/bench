---
name: MX-mx09-h06
description: |
  Evaluates email priority using the shared conditional framework for service failure, deadline, no workaround, customer impact, executive sender, and urgent request conditions.
---

# MX-mx09-h06  

## Purpose  
Determine email priority by delegating to the standardized conditional evaluation framework.  

## When to Use  
- Emails requiring priority classification based on service failure, deadline, no workaround, customer impact, executive sender, or urgent request conditions.  

## Inputs / Expected Context  
- Boolean flags for:  
  - `a`: Service failure (true/false)  
  - `b`: Customer's business affected (true/false)  
  - `c`: No workaround available (true/false)  
  - `d`: Deadline stated (true/false)  
  - `e`: Sender is an executive (true/false)  
  - `f`: Explicit urgent request (true/false)  

## Workflow  
[reuse skill: email-priority-determination | when: a, b, c, d, e, or f are true | provides: priority P0, P1, P2, or P3]  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f) is evaluated.  
- Validate that the priority aligns with the shared framework's logic.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
