# Valve Effect Determination Based on Tank Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after a single valve opens, based on comparisons between its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (A/B for V1, B/C for V2, C/D for V3).  
2. Compare the left and right tanks in the valve's assignment to determine the relationship (HIGH, EQUAL, or LOW).  
3. Apply the valve's predefined effect based on the comparison result.  
4. Adjust all tanks simultaneously and clamp negative values to zero.  

## Retrieved Lessons
- **valve-effect-determination-based-on-tank-comparison**: Use the comparison result to select the valve's effect. For V1 with EQUAL comparison: A decreases by 1, B remains unchanged, and C increases by 1.  

## Execution Checklist
- **Compare Assigned Tanks**: For V1 (A/B), check if A equals B.  
- **Apply Valve Effect**:  
  - A: 2 → 1 (decrease by 1)  
  - B: 2 → 2 (no change)  
  - C: 1 → 2 (increase by 1)  
  - D: 2 → 2 (no change)  
- **Clamp to Zero**: All values remain non-negative.  

## Cautions
- Assumes the comparison result (EQUAL) is accurate.  
- Conflicting or untested cases (e.g., V2's LOW effect on D) are noted as unresolved.  
- Current observations and environment feedback always override this skill.