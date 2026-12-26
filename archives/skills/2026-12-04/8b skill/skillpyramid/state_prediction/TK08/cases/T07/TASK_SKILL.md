# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens based on comparisons between connected tanks. Each valve (V1-V3) has fixed adjustments for LOW, EQUAL, and HIGH comparisons.

## Possible Strategies
1. Identify tanks connected to the target valve (V2 connects B and C)
2. Verify the comparison state (EQUAL) between these tanks
3. Apply the valve's fixed level change pattern for EQUAL comparisons
4. Calculate new levels with simultaneous changes and zero-clamping

## Retrieved Lessons
- For V2 (B & C), EQUAL comparison results in no level changes
- Tank levels are nonnegative integers with no upper limit
- All changes from valve opening happen simultaneously

## Execution Checklist
- Confirm valve action is V2
- Verify B and C levels are equal (4 and 4)
- Apply EQUAL rule: no change to B or C
- Maintain original levels for all tanks
- Clamp values to zero (not needed here)

## Cautions
- Ensure simultaneous changes for all connected tanks
- No changes occur for EQUAL comparisons on V2
- Verify levels remain nonnegative (already satisfied)

Current observations and environment feedback always override this skill.