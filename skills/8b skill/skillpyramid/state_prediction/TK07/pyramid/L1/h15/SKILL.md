---
name: state-prediction-tk07-h15
description: |
  Skill: Valve Delta Rules for Comparison Cases (reused from valve-delta-application)
---

### Skill: Valve Delta Rules for Comparison Cases

**Purpose**  
Identify the correct delta vector for a valve-comparison case and delegate delta application to the standardized "valve-delta-application" skill.

**When to Use**  
- When a valve (V1, V2, or V3) is specified to open.  
- When the comparison between its connected tanks determines the delta vector.  
- When the task requires updating all four tanks simultaneously based on the valve's rules.  

**Inputs / Expected Context**  
- Current water levels of tanks A, B, C, D in [A, B, C, D] order.  
- Specified valve (V1, V2, or V3) to open.  
- Predefined delta vectors for each valve-comparison case (HIGH/EQUAL/LOW).  

**Workflow**  
1. **Determine Comparison Case**:  
   - For the specified valve, compare the levels of its connected tanks:  
     - V1 (A-B): Compare A and B.  
     - V2 (B-C): Compare B and C.  
     - V3 (C-D): Compare C and D.  
   - Classify as HIGH (left > right), EQUAL (left == right), or LOW (left < right).  

2. **Delegate Delta Application**:  
   [reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-vector-application]  
   - Trigger the "valve-delta-application" skill with the identified comparison case and valve.  

**Verification**  
- Confirm the comparison case is correctly identified.  
- Ensure the delta vector is applied to all four tanks via the shared skill.  
- Validate negative values are clamped to zero.  

**Constraints / Guardrails**  
- The delta vectors must be predefined for each valve-comparison case.  
- The comparison is strictly between the valve's connected tanks.  
- The delta vector must apply to all four tanks, even if the valve connects only two.  
- No partial or delayed application of deltas.  

**Output**  
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after applying the delta vector.
