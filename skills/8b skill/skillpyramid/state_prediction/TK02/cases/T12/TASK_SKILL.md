# Predict Water Levels After Opening V1 with LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, and D after opening valve V1 with a LOW comparison case, using standardized delta vectors from retrieved patterns.

## Possible Strategies
1. Confirm valve action is V1 and comparison case is LOW (A < B)
2. Retrieve delta vector for V1-LOW from valve-low-delta-v1-v2-v3: [+1, 0, 0, 0]
3. Apply delta to all four tanks simultaneously
4. Clamp values to ≥0 after applying deltas

## Retrieved Lessons
- **Valve V1 LOW Delta**: Apply `[+1, 0, 0, 0]` to all tanks simultaneously (from valve-low-delta-v1-v2-v3)
- **Clamping Rule**: Set any negative result to 0 (from general benchmark rules)
- **Simultaneous Updates**: All four tanks receive the full delta vector at once (from multiple trajectory examples)

## Execution Checklist
- **Confirm Valve**: Ensure action is V1 (given in task instruction)
- **Verify Comparison**: Check A < B (4 < 8) confirms LOW case
- **Apply Delta**: 
  - A: 4 + 1 = 5
  - B: 8 + 0 = 8
  - C: 5 + 0 = 5
  - D: 6 + 0 = 6
- **Clamp Values**: All values ≥0, no changes needed

## Cautions
- Ensure delta vector applies to all four tanks simultaneously (not just connected tanks)
- Clamp results to zero for negative values (though not needed here)
- Verify comparison case matches LOW condition before applying delta

Current observations and environment feedback always override this skill.