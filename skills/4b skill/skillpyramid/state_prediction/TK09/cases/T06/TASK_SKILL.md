# Valve V2 (LOW Comparison) State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a LOW comparison between B and C.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V2 (assigned to tanks B and C).
2. **Determine Comparison**: Compare B and C levels. If B < C, use the LOW case rule.
3. **Retrieve Delta**: Apply the fixed delta vector for V2 and LOW case.
4. **Apply Changes**: Update all four tanks simultaneously, clamping to zero if negative.

## Retrieved Lessons
- **V2 (LOW)**: Delta `[0, 0, 0, +1]` (D increases by 1) from trajectories H05, H19, and H20.
- **Zero-clamping**: Ensure all tank levels are non-negative after updates.
- **Consistency Check**: Resolve conflicts by prioritizing majority-supported rules (e.g., H19 and H05 override H20's conflicting case).

## Execution Checklist
1. **Confirm Valve**: Action is "V2".
2. **Compare B and C**: Original levels [5, 2, 4, 5] → B=2, C=4 → B < C (LOW).
3. **Apply Delta**: `[0, 0, 0, +1]` (D increases by 1).
4. **Update Tanks**:
   - A: 5 + 0 = 5
   - B: 2 + 0 = 2
   - C: 4 + 0 = 4
   - D: 5 + 1 = 6
5. **Validate**: All values ≥ 0.

## Cautions
- **Conflict Resolution**: If trajectory data contradicts (e.g., H20's step 5), prioritize majority-supported rules.
- **Unresolved Cases**: No evidence for V2 in EQUAL or HIGH comparisons; avoid assuming rules outside tested cases.
- **Environment Feedback**: Current observation overrides skill logic if discrepancies arise.

Current observations and environment feedback always override this skill.