---
name: Hierarchical-Email-Priority-Evaluation-Framework
description: |
  **Abstract Task Schema for Email Priority Assignment**
---

# Hierarchical Email Priority Evaluation Framework

## Purpose  
Define a structured, hierarchical evaluation process for assigning email priorities (P0-P3) based on ordered condition checks, ensuring higher-priority conditions override lower ones.

## When to Use  
When evaluating the priority of an email based on predefined conditions (service failure, business impact, deadlines, executive involvement, urgency, etc.).

## Inputs / Expected Context  
- An email with observable facts:  
  - **a**: Service failure  
  - **b**: Business impact  
  - **c**: Workaround availability  
  - **d**: Deadline  
  - **e**: Executive sender  
  - **f**: Urgent request  

- No prior context beyond the email content.

## Workflow  
1. **Executive Override (e)**:  
   - If **e** is true, assign **P0** immediately.  
2. **Urgency (f)**:  
   - If **f** is true, assign **P0** if paired with **a**, **b**, or **d**; otherwise, assign **P2**.  
3. **Critical Failure (a + b + c)**:  
   - If **a**, **b**, and **c** are all true, assign **P0**.  
4. **Deadline (d)**:  
   - If **d** is true and no higher conditions apply, assign **P1**.  
5. **Workaround Availability (c)**:  
   - If **c** is true and no higher conditions apply, assign **P2**.  
6. **Default**:  
   - If none of the above apply, assign **P3**.

## Verification  
- Confirm that the **first true condition** in the ordered list determines the priority.  
- Validate that **higher-priority conditions** (e.g., **e**, **f**) override lower ones (e.g., **d**, **c**).  
- Ensure **default** is only applied when no conditions are met.

## Constraints / Guardrails  
- **Strict evaluation order**: Conditions must be checked in the specified sequence.  
- **No overrides**: Lower-priority conditions (e.g., **d**, **c**) cannot override higher ones (e.g., **e**, **f**).  
- **No assumptions**: Default to **P3** only when no conditions are explicitly met.

## Output  
A **priority label (P0, P1, P2, or P3)** determined by the hierarchical evaluation of email conditions.  

---  

This skill encapsulates the shared evaluation pattern across all 20 specific priority assignment rules. It defines a strict hierarchical order of condition checks (executive override > urgency > critical failure > deadline > workaround > default) that directly maps to how each individual skill resolves priority conflicts. This pattern represents a higher-level task schema that the specific skills implement as concrete instances.
