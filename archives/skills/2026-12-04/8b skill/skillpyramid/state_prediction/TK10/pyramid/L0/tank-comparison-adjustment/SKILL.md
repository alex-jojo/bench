---
name: tank-comparison-adjustment
description: |
  Adjust tank levels based on comparison between connected tanks, applying specific rules for the valve.
---

### Skill: Tank Comparison Adjustment

**Purpose**  
Adjust tank levels based on the comparison between connected tanks (V1: A-B, V2: B-C, V3: C-D) using predefined rules for each valve type. This skill handles comparison determination, adjustment application, and simultaneous level changes with clamping.

**When to Use**  
When a valve is opened, compare the left and right tanks it connects. Apply the adjustment rule for the valve type and comparison result (HIGH, EQUAL, LOW). All changes occur simultaneously, and levels below zero are clamped to zero.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Compare Tanks**: Determine the comparison type (HIGH, EQUAL, LOW) between the two tanks connected by the valve.  
   - **HIGH**: Left tank level > Right tank level.  
   - **EQUAL**: Left tank level == Right tank level.  
   - **LOW**: Left tank level < Right tank level.  
2. **Apply Adjustment**: Use the valve-specific rule for the comparison type to adjust the tanks.  
   - **V1 (A-B)**:  
     - **HIGH (A > B)**: Increase A by 1.  
     - **LOW (A < B)**: Decrease B by 1.  
     - **EQUAL**: No change.  
   - **V2 (B-C)**:  
     - **HIGH (B > C)**: Decrease B by 1.  
     - **LOW (B < C)**: Decrease C by 1.  
     - **EQUAL**: No change.  
   - **V3 (C-D)**:  
     - **HIGH (C > D)**: Decrease C by 1.  
     - **LOW (C < D)**: Decrease D by 1.  
     - **EQUAL**: No change.  
3. **Simultaneous Changes**: Apply all adjustments at once. If any tank's level drops below zero, set it to zero.  

**Verification**  
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the valve's rules for the comparison.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment.

[reuse skill: tank-comparison-adjustment | when: valve activation | provides: standardized comparison and adjustment logic]
