---
name: valve-action-framework-based-on-comparison-cases
description: |
  Abstract framework for predicting tank level changes based on valve actions and tank comparisons
---

### Valve Action Framework Based on Comparison Cases

**Purpose**  
Define a generalizable method for determining tank level changes when a valve is opened, based on the relative levels of its assigned tanks and predefined delta vectors for comparison cases (HIGH, LOW, EQUAL).

**When to Use**  
When predicting the outcome of opening a specific valve (V1, V2, or V3) in a system with four tanks (A, B, C, D), where the valve's effect depends on the relative levels of its assigned tanks.

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- The specific valve to open (V1, V2, or V3)  
- Predefined delta vectors for the valve’s comparison cases (HIGH, LOW, EQUAL)  

**Workflow**  
1. **Identify the valve** (V1, V2, or V3) and its assigned tanks:  
   - V1: A and B  
   - V2: B and C  
   - V3: C and D  
2. **Compare the levels** of the assigned tanks to determine the case:  
   - HIGH: left level > right level  
   - EQUAL: left level = right level  
   - LOW: left level < right level  
3. **Apply the predefined delta vector** for the valve and comparison case.  
4. **Clamp all tank levels to ≥0** after applying the delta.  

**Verification**  
- Confirm that the applied delta matches the valve’s assigned tanks and the observed comparison case.  
- Ensure no tank level falls below zero after clamping.  

**Constraints / Guardrails**  
- Delta vectors are valve-specific and depend on the comparison case (HIGH, LOW, EQUAL).  
- Only the specified valve is opened; others remain inactive.  
- Changes to all four tanks are applied simultaneously.  

**Output**  
A predicted state [A', B', C', D'] after opening the specified valve, based on the comparison case and predefined delta vector.
