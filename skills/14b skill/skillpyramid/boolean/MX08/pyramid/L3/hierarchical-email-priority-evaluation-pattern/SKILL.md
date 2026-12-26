---
name: hierarchical-email-priority-evaluation-pattern
description: |
  **Abstract Pattern for Hierarchical Email Priority Evaluation**
---

# Hierarchical Email Priority Evaluation Pattern  

## Purpose  
Define the high-level schema for determining email priority (P0-P3) through a strict hierarchical evaluation of six binary conditions: service failure (a), business impact (b), workaround availability (c), deadlines (d), executive sender (e), and explicit urgency requests (f). This pattern captures the shared structure across all specific implementations.  

## When to Use  
When designing or analyzing email prioritization systems that rely on ordered condition checks to determine urgency levels.  

## Inputs / Expected Context  
- A set of six binary facts:  
  - **a**: Service failure reported  
  - **b**: Customer business is affected  
  - **c**: No workaround is available  
  - **d**: Deadline stated  
  - **e**: Sender is an executive  
  - **f**: Explicit request for urgent/immediate action  

## Workflow  
1. **Ordered Condition Checks**:  
   - Evaluate conditions in a strict sequence: **a > b > c > d > e > f**.  
   - Higher-priority conditions override lower ones.  
2. **Priority Mapping**:  
   - **P0**: Triggered by **a + b + c** (service failure, business impact, no workaround).  
   - **P1**: Triggered by **f + d** or **b + d** (urgent request + deadline, or business impact + deadline).  
   - **P2**: Triggered by **e** (executive sender) or **d** (deadline) if no higher conditions apply.  
   - **P3**: Default if none of the above conditions are met.  

## Verification  
- Confirm that conditions are evaluated in the specified order and that higher-priority conditions override lower ones.  
- Ensure that explicit urgency (f) or deadlines (d) only elevate priority when paired with other conditions (e.g., b for P1, e for P2).  

## Constraints / Guardrails  
- **Evaluation Order**: Conditions must be checked sequentially (P0 > P1 > P2 > P3).  
- **Non-Overriding Factors**: Individual factors like **e** or **d** alone do not trigger higher priorities unless paired with other conditions.  
- **Urgency Requires Explicit Request**: **f** must be explicitly stated to trigger P1 or P2.  

## Output  
A high-level schema for structuring email priority evaluation systems that align with the organization's hierarchical policy. This pattern enables consistent implementation across all lower-level skills (e.g., `email-priority-evaluation-framework`, `MX-mx08-hXX`).
