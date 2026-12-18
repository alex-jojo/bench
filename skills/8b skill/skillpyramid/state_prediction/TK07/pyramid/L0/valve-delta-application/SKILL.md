---
name: valve-delta-application
description: |
  Applies delta vectors to four tanks (A, B, C, D) simultaneously with clamping to zero
---

### Skill: Valve Delta Application

**Purpose**  
Apply a predefined delta vector to all four tanks (A, B, C, D) simultaneously, clamping any negative values to zero. This skill assumes the delta vector has already been determined based on valve-comparison cases.

**When to Use**  
- When a delta vector is available for a valve-comparison case.  
- When all four tanks must be updated with the same delta vector.  
- When negative values must be clamped to zero.  

**Inputs / Expected Context**  
- Current water levels of tanks A, B, C, D in [A, B, C, D] order.  
- Predefined delta vector for the valve-comparison case (e.g., [0, -1, +1, 0]).  

**Workflow**  
1. **Apply Delta Simultaneously**:  
   - Update all four tanks using the delta vector:  
     `next_state[i] = max(0, before[i] + delta[i])`  
   - Apply changes to all tanks (A, B, C, D) regardless of direct valve connection.  

2. **Clamp to Zero**:  
   - If any tank's level drops below zero after applying the delta, set it to zero.  

**Verification**  
- Confirm that the delta vector is applied to all four tanks simultaneously.  
- Ensure negative values are clamped to zero.  

**Constraints / Guardrails**  
- The delta vector must be predefined and passed as input.  
- No partial or delayed application of deltas.  
- The delta vector must apply to all four tanks, even if the valve connects only two.  

**Output**  
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after applying the delta vector.
