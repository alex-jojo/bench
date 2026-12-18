---
name: state-prediction-tk07-h20
description: |
  Skill: Valve Delta Rules with Delta Application Reuse
---

### Skill: Valve Delta Rules with Delta Application Reuse

**Purpose**  
Determine delta vectors for valve-comparison cases and delegate delta application to a standardized skill.

**When to Use**  
- When predicting water level changes after opening a valve (V1, V2, or V3).  
- When the delta vector depends on the valve and comparison case (HIGH/EQUAL/LOW) between connected tanks.  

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

2. **Select Delta Vector**:  
   - Retrieve the predefined delta vector for the valve and comparison case (e.g., V1-HIGH: [-1, -1, +1, +1]).  

[reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-apply]

**Verification**  
- Confirm that the delta vector is applied to all four tanks simultaneously.  
- Ensure negative values are clamped to zero.  
- Validate that the comparison case correctly identifies the valve's behavior.  

**Constraints / Guardrails**  
- The delta vectors must be predefined for each valve-comparison case.  
- The comparison is strictly between the valve's connected tanks.  
- The delta vector must apply to all four tanks, even if the valve connects only two.  
- No partial or delayed application of deltas.  

**Output**  
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after applying the delta vector.
