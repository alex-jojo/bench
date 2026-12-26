---
name: valve-comparison-delta-framework
description: |
  Abstract framework for applying valve action deltas based on tank comparisons
---

### Valve-Comparison Delta Application Framework  

**Purpose**  
Define a general process for updating tank levels by applying valve-specific delta changes conditioned on tank comparisons (HIGH, EQUAL, LOW).  

**When to Use**  
When executing a valve action that depends on the relative levels of its assigned tanks (e.g., V1 for A-B, V2 for B-C, V3 for C-D).  

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Predefined delta rules for the valve's comparison cases (HIGH, EQUAL, LOW)  

**Workflow**  
1. Identify the valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D).  
2. Compare the assigned tanks to determine the case (HIGH, EQUAL, or LOW).  
3. Retrieve the delta vector for the valve and comparison case from predefined rules.  
4. Apply the delta vector to all four tanks simultaneously.  
5. Clamp any negative tank levels to 0.  

**Verification**  
- Confirm the delta vector matches the valve's comparison case.  
- Ensure all tank levels are non-negative after updates.  

**Constraints / Guardrails**  
- Delta rules must be explicitly defined for each valve-comparison case.  
- Changes are applied atomically; partial updates are invalid.  
- Unobserved cases (e.g., V1 in EQUAL) require additional data before application.  

**Output**  
Updated tank levels [A', B', C', D'] after applying the valve's delta based on the comparison case.
