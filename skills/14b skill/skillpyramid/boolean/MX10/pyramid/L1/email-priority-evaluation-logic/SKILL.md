---
name: email-priority-evaluation-logic
description: |
  **Abstract Skill for Email Priority Evaluation**
---

# Email Priority Evaluation Logic

## Purpose
Evaluate the priority of an email based on a three-stage condition hierarchy that determines urgency levels (P0 to P3) by checking for critical failure conditions, executive/deadline urgency, and urgent request/workaround conditions in sequence.

## When to Use
When determining the priority of an email according to organizational policy, following a structured condition evaluation order.

## Inputs / Expected Context
- Email content with explicit mentions of service failure (a), business impact (b), workaround availability (c), deadline (d), sender role (e), and urgency request (f).

## Workflow
1. **Stage 1 (Critical Failure):**  
   Check if the email reports a service failure (a), business impact (b), and a deadline (d). If all three are true, assign **P0**.  
2. **Stage 2 (Executive/Deadline Urgency):**  
   If Stage 1 fails, check if the sender is an executive (e) and/or a deadline (d) is stated. If true, assign **P1**.  
3. **Stage 3 (Urgent Request/Workaround):**  
   If Stages 1 and 2 fail, check if the sender explicitly requests urgent action (f) or no workaround is available (c). If true, assign **P2**.  
4. **Default (P3):**  
   If none of the above conditions are met, assign **P3**.

## Verification
- Confirm that the evaluation follows the condition hierarchy in order, applying the first true condition.  
- Validate that the priority label aligns with the resolved condition (e.g., P0 for critical failure, P1 for executive/deadline, etc.).

## Constraints / Guardrails
- **Condition Order Matters:** Lower priority conditions must not override earlier conditions.  
- **Deadline Handling:** A deadline (d) alone can trigger P1 or P0 depending on context.  
- **Urgency Overrides:** Explicit urgency (f) or no workaround (c) only apply if higher-stage conditions are false.  
- **No Conflicts:** The evaluation assumes mutually exclusive condition triggers based on the task's explicit rules.

## Output
A priority label (P0, P1, P2, or P3) based on the email's content and the structured evaluation hierarchy.
