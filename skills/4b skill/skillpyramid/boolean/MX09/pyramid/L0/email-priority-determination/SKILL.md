---
name: email-priority-determination
description: |
  A structured framework to evaluate email priorities based on service failure, customer impact, no workaround, deadline, executive sender, and urgent request conditions.
---

# Email Priority Determination  

## Purpose  
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.  

## When to Use  
- Emails requiring urgent priority classification.  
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
1. **Check service failure (a):**  
   [reuse skill: condition-a | when: a is true | provides: priority P0]  
2. **Else check deadline (d):**  
   [reuse skill: condition-d | when: d is true | provides: priority P0]  
3. **Else check no workaround (c):**  
   [reuse skill: condition-c | when: c is true | provides: priority P2]  
4. **Else check customer impact (b):**  
   [reuse skill: condition-b | when: b is true | provides: priority P1]  
5. **Else check executive sender (e) or urgent request (f):**  
   [reuse skill: condition-e-f | when: e or f is true | provides: priority P0 or P3]  
6. **Default:**  
   [reuse skill: default-priority | when: none of the above | provides: priority P3]  

## Verification  
- Confirm the first true condition in the sequence (a → d → c → b → e/f).  
- Validate that the priority aligns with the first applicable condition.  

## Constraints / Guardrails  
- Conditions are evaluated in strict order: a > d > c > b > e/f.  
- Deadlines (d) override other factors if stated explicitly.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P0**: Service failure, deadline, or executive/urgent request.  
- **P1**: Customer business impact.  
- **P2**: No workaround available.  
- **P3**: None of the conditions apply.
