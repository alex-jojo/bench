---
name: hierarchical-email-priority-evaluation
description: |
  **Abstract Pattern for Hierarchical Email Priority Evaluation**
---

# Hierarchical Email Priority Evaluation  

## Purpose  
Define the abstract structure for determining email priority (P0-P3) through a strict hierarchical evaluation of conditions, ensuring consistency across all specific implementations.  

## When to Use  
When designing or evaluating email prioritization systems that rely on structured, ordered condition checks involving service failure, business impact, workaround availability, deadlines, executive senders, and explicit urgency requests.  

## Inputs / Expected Context  
- A set of six binary facts:  
  - **a**: Service failure reported  
  - **b**: Customer business is affected  
  - **c**: No workaround is available  
  - **d**: Deadline stated  
  - **e**: Sender is an executive  
  - **f**: Explicit request for urgent/immediate action  

## Workflow  
1. **P0 Priority Check**:  
   - If **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true → Assign **P0**.  
   - This condition takes precedence over all others.  

2. **P1 Priority Check**:  
   - If **f (explicit urgency)** and **d (deadline)** are both true, **or** **b (business impact)** and **d (deadline)** are both true → Assign **P1**.  
   - This applies only if **P0 conditions are false**.  

3. **P2 Priority Check**:  
   - If **e (executive sender)** is true **or** **d (deadline)** is true → Assign **P2**.  
   - This applies only if **P0 and P1 conditions are false**.  

4. **Default to P3**:  
   - If none of the above conditions are met → Assign **P3**.  

## Verification  
- Ensure that conditions are evaluated in strict order (P0 > P1 > P2 > P3).  
- Confirm that higher-priority conditions (e.g., P0) override lower ones (e.g., P1 or P2).  

## Constraints / Guardrails  
- **Evaluation Order**: Conditions must be checked in the specified sequence.  
- **Non-Overriding Factors**: Individual factors like **e (executive)** or **d (deadline)** alone do not trigger higher priorities unless paired with other conditions (e.g., **e + f** for P1 or **d + b** for P1).  
- **Urgency Requires Explicit Request**: **f (urgent request)** must be explicitly stated to trigger P1 or P2.  

## Output  
A priority label (P0-P3) determined by the hierarchical evaluation of email content, sender role, and stated deadlines.
