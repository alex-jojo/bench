---
name: mx-email-priority-evaluation-schema
description: |
  **Email Priority Evaluation Schema**
---

# Email Priority Evaluation Schema

## Purpose  
Define the hierarchical logic for determining email priority (P0-P3) by evaluating three ordered conditions composed of six distinct facts (a-f) in sequence. This schema encapsulates the shared evaluation pattern across all instance-specific priority rules.

## When to Use  
When assessing the urgency of an email based on:  
- a = Service failure  
- b = Business impact  
- c = No workaround  
- d = Deadline specified  
- e = Executive sender  
- f = Urgent/immediate action requested  

## Inputs / Expected Context  
A complete email with observable facts (a-f) that must be used exactly once across all conditions.

## Workflow  
1. **Condition 1**: Evaluate in this order:  
   - If **(a AND b AND c)** is true → **P0**  
   - Else if **(a AND b)** is true (with c false) → **P0**  
   - Else if **(d AND f)** is true → **P0**  
   - Else if **(c AND d)** is true → **P1**  
   - Else if **(e AND f)** is true → **P1**  

2. **Condition 2**: If Condition 1 is false:  
   - If **(e AND f)** is true → **P2**  
   - Else if **(c AND d)** is true → **P1**  
   - Else if **f** is true → **P2**  

3. **Condition 3**: If Conditions 1-2 are false:  
   - If **d** is true → **P1**  
   - Else if **e** is true → **P2**  

4. **Default**: If all conditions are false → **P3**  

## Verification  
- Ensure the six facts (a-f) are used **exactly once** across all conditions.  
- Confirm the **first true condition** determines the priority, overriding lower conditions.  
- Validate that **P3** is only applied when **no conditions** are met.  

## Constraints / Guardrails  
- Conditions must be evaluated **strictly in sequence** (1 → 2 → 3).  
- No fact may be reused across conditions.  
- A **deadline (d)** alone does not justify **P1** unless paired with **f** or **c**.  
- **Executive sender (e)** alone does not justify **P2** unless paired with **f**.  

## Output  
A priority label (P0-P3) determined by the **first true condition** in the evaluation sequence.
