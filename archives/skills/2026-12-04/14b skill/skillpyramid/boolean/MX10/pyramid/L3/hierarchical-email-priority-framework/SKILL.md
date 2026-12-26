---
name: Hierarchical-Email-Priority-Framework
description: |
  A generalized schema for evaluating email urgency through ordered condition hierarchies (a+b+c > d+e+f > default P3) with explicit priority mappings, exception handling, and constraint-based evaluation.
---

# Hierarchical Email Priority Framework  

## Purpose  
Provide a reusable, high-level schema for determining email priority (P0-P3) by evaluating three ordered condition groups:  
1. Service failure + business impact + workaround status (a+b+c)  
2. Deadline + executive sender + urgent request (d+e+f)  
3. Default fallback (P3)  

## When to Use  
When assessing email urgency based on predefined factual triggers (a-f) and their combinations, ensuring consistency across prioritization rules.  

## Inputs / Expected Context  
- Six binary facts:  
  - a: Service failure  
  - b: Customer business affected  
  - c: No workaround available  
  - d: Deadline stated  
  - e: Executive sender  
  - f: Urgent action requested  

## Workflow  
1. **Condition 1 Evaluation**:  
   - If **a (service failure)** and **b (business impact)** are true, and **c (no workaround)** is also true → Assign **P0**.  
   - If **a** and **b** are true but **c** is false → Assign **P1**.  
   - If **a** or **b** is false → Proceed to Condition 2.  

2. **Condition 2 Evaluation**:  
   - If **d (deadline)** is true and paired with **e (executive)** or **f (urgent request)** → Assign **P1**.  
   - If **a** is true and paired with **d** or **e/f** → Assign **P0**.  
   - If **d** is true but **e/f** are false → Assign **P2**.  

3. **Default Rule**:  
   - If all conditions are false → Assign **P3**.  

## Verification  
- Confirm priority matches the first true condition in the evaluation order.  
- Validate against explicit rules:  
  - **a + b** overrides **d + e/f**.  
  - **f** alone does not trigger **P0/P1** unless paired with **a/d**.  
  - **P3** is reserved for cases where **a, b, d, e, f** are all false.  

## Constraints / Guardrails  
- **Order precedence**: Higher-priority conditions (a+b+c) override lower ones (d+e+f).  
- **No standalone urgency**: **f** alone does not escalate priority unless paired with **a** or **d**.  
- **Default strictness**: **P3** is applied only when all conditions are explicitly false.  

## Output  
A priority label (P0-P3) determined by the evaluation of ordered conditions and factual triggers, ensuring consistency with lower-level rules (MX-mx10-h01 to h20).
