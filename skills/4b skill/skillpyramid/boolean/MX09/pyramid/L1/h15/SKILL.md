---
name: MX-mx09-h15
description: |
  Determines email priority based on deadline (d) and other conditions, delegating to the shared priority evaluation framework.
---

# MX-mx09-h15: Deadline-Driven Priority Assignment

## Purpose  
Assign priority P1 when a deadline is explicitly stated, delegating to the shared priority evaluation framework for other conditions.

## When to Use  
- Emails with explicitly stated deadlines (d).  
- When deadline (d) is the primary trigger for priority determination.

## Inputs / Expected Context  
- Boolean flags for:  
  - `d`: Deadline stated (true/false)  
  - `a`: Service failure (true/false)  
  - `b`: Customer's business affected (true/false)  
  - `c`: No workaround available (true/false)  
  - `e`: Sender is an executive (true/false)  
  - `f`: Explicit urgent request (true/false)  

## Workflow  
1. **Check for deadline (d):**  
   [reuse skill: email-priority-determination | when: d is true | provides: priority evaluation]  
2. **Else check other conditions:**  
   [reuse skill: email-priority-determination | when: d is false | provides: priority evaluation]  

## Verification  
- Confirm the priority is determined by the shared framework (email-priority-determination).  
- Validate that deadlines (d) are prioritized as per the shared skill's logic.  

## Constraints / Guardrails  
- Deadlines (d) always override other conditions if stated explicitly.  
- The shared skill handles all conditions in sequence: a → d → c → b → e/f.  
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.  

## Output  
- **P1**: If a deadline (d) is explicitly stated.  
- **P0/P1/P2/P3**: Based on the shared framework's evaluation of other conditions.
