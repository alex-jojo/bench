---
name: state-prediction-tk12-h11
description: |
  Skill: Valve Effects Based on Comparison with Reused Tank Adjustment
---

### Skill: Valve Effects Based on Comparison

**Purpose**  
Apply valve effects based on tank comparisons, reusing standardized left-tank adjustment logic for V1 and V3.

**When to Use**  
- When a valve (V1 or V3) is opened exactly once.  
- When the comparison between connected tanks determines the adjustment.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1 or V3) to be opened.  
- The comparison result (HIGH, EQUAL, LOW) between the connected tanks.  

**Workflow**  
1. **Evaluate the valve and its connected tanks**:  
   - **Valve V3 (C and D):**  
     - [reuse skill: adjust-left-tank-by-comparison | when: C > D | provides: left tank adjustment]  
     - **EQUAL (C = D):** No change.  
     - [reuse skill: adjust-left-tank-by-comparison | when: C < D | provides: left tank adjustment]  
   - **Valve V1 (A and B):**  
     - [reuse skill: adjust-left-tank-by-comparison | when: A > B | provides: left tank adjustment]  
     - **EQUAL (A = B):** No change.  
     - [reuse skill: adjust-left-tank-by-comparison | when: A < B | provides: left tank adjustment]  

2. **Clamp tank levels** to ≥0 if negative after adjustments.  

**Verification**  
- Confirm left tanks (A/B/C) are adjusted by ±1 based on comparison.  
- Ensure right tanks (B/C/D) remain unchanged.  
- Validate levels are clamped to ≥0.  

**Constraints / Guardrails**  
- Only V1 and V3 are supported; V2 rules remain untested.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

**Unresolved Cases**  
- **Valve V2 (B and C):** No observations in the provided trajectory, so its rules remain untested.  
- **Inconsistent C/D Changes:** The second step's after state shows C and D changes not explained by V1's rules, suggesting potential data errors or unaccounted factors (e.g., overlapping valve effects or budget constraints).  

**Output**  
- Updated levels of the four tanks in [A, B, C, D] order after adjustment.
