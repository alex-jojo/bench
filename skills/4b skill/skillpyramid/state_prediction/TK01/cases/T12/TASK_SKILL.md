# Valve V3 EQUAL State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V3 with EQUAL comparison case, applying fixed delta vectors to all four tanks.

## Possible Strategies
1. **Identify Valve**: Confirm the active valve is V3 (C/D tanks).  
2. **Compare Tanks**: Evaluate C and D levels for EQUAL (C = D).  
3. **Apply Delta Vector**: Use predefined rules for V3-EQUAL: `[0, 0, 0, +1]`.  
4. **Update Tanks**: Apply delta to all four tanks simultaneously, clamping negatives to zero.  
5. **Output Result**: Return final levels [A, B, C, D].

## Retrieved Lessons
- **Valve Rules**: V3-EQUAL delta is `[0, 0, 0, +1]` (confirmed in trajectory H15).  
- **Comparison Logic**: EQUAL means C and D levels are equal before opening V3.  
- **Delta Application**: Updates apply to all tanks regardless of valve assignments.  

## Execution Checklist
1. **Confirm Valve**: Check action is "V3".  
2. **Compare C and D**: Ensure C = D (EQUAL) in before state.  
3. **Fetch Delta**: Use `[0, 0, 0, +1]` for V3-EQUAL.  
4. **Apply Updates**:  
   - A: `max(0, 3 + 0)` → 3  
   - B: `max(0, 8 + 0)` → 8  
   - C: `max(0, 2 + 0)` → 2  
   - D: `max(0, 2 + 1)` → 3  
5. **Return Result**: Final levels `[3, 8, 2, 3]`.

## Cautions
- Assumes delta vectors are pre-defined and match the retrieved rules.  
- Invalid if the comparison case is not EQUAL or if rules are inconsistent.  
- Zero-clamping is enforced for all tanks.  
- Trajectory H15 confirms V3-EQUAL delta, but other cases remain unverified.  
Current observations and environment feedback always override this skill.