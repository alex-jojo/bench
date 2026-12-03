# Valve V1 Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening valve V1, applying comparison-based adjustments to connected tanks A and B.

## Possible Strategies
1. Identify the connected tanks for V1 (A-B)
2. Apply adjustment rules based on the LOW comparison (A < B)
3. Ensure all changes occur simultaneously
4. Clamp values to non-negative integers

## Retrieved Lessons
- **Adjustment Logic**: When V1 is opened, the left tank (A) is adjusted based on the A-B comparison:
  - LOW (A < B): A increases by 1, B remains unchanged
  - EQUAL (A = B): No change
  - HIGH (A > B): A decreases by 1
- **Isolation Principle**: Only the connected tanks (A-B) are modified; C and D remain unchanged
- **Clamping Rule**: All tank levels must be ≥0 after adjustment

## Execution Checklist
- **Verify Connection**: Confirm V1 connects tanks A and B
- **Check Comparison**: Confirm comparison is LOW (A < B)
- **Apply Adjustment**: 
  - Tank A: 3 + 1 = 4
  - Tank B: 8 (unchanged)
  - Tanks C and D: remain 6 and 6
- **Validate Clamping**: All values are ≥0
- **Final Output**: [4, 8, 6, 6]

## Cautions
- This skill assumes the observed adjustment pattern (LOW → A+1) is consistent
- No cascading effects beyond the connected pair (A-B)
- The comparison is pre-determined as LOW in this instance

Current observations and environment feedback always override this skill.