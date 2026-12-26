---
name: condition-based-email-priority-assignment
description: |
  **Abstract Skill:**
---

Evaluate email urgency based on three ordered conditions: service failure, business impact/deadline, and executive/urgent request, assigning P0-P3 based on the first met condition.

# Condition-Based Email Priority Assignment

## Purpose
Determine the urgency priority (P0-P3) of an email by evaluating three ordered conditions in sequence, with higher-priority conditions overriding lower ones.

## When to Use
When assessing the priority of an email based on predefined conditions related to service failures, business impact, deadlines, executive involvement, and urgency requests.

## Inputs / Expected Context
- Email content containing facts:  
  a = service failure  
  b = business impact  
  c = no workaround  
  d = deadline  
  e = executive sender  
  f = urgent request  

## Workflow
1. **Condition 1 (Highest Priority):**  
   - If **a** (service failure) is true → Assign **P0**.  
2. **Condition 2 (Next Priority):**  
   - If **(b AND c)** or **d** (deadline) is true → Assign **P1**.  
3. **Condition 3 (Lower Priority):**  
   - If **(e AND f)** (executive sender + urgent request) is true → Assign **P2**.  
4. **Default (No Conditions Met):**  
   - Assign **P3**.  

## Verification
- Confirm the email meets **exactly one** of the conditions in order.  
- Ensure no higher-priority condition is unmet before applying a lower one.  
- Validate that the assigned priority matches the first true condition in the hierarchy.  

## Constraints / Guardrails
- Conditions must be evaluated **strictly in order**; later conditions do not override earlier ones.  
- A deadline (d) alone is sufficient for **P1** (no need for business impact or workaround).  
- An executive sender (e) **without** an urgent request (f) does **not** trigger P2.  
- The presence of a deadline (d) or business impact (b) **does not** override a service failure (a).  

## Output
A priority label (P0-P3) based on the first met condition in the hierarchy.
