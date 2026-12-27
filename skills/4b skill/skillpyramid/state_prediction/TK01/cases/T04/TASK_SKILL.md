# Valve State Prediction (Tk01-H02)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve (V1, V2, or V3) based on comparison cases and predefined delta vectors.

## Possible Strategies
1. **Identify Valve**: Determine the active valve (V1: A/B, V2: B/C, V3: C/D).  
2. **Compare Tanks**: Evaluate the comparison case (HIGH, EQUAL, LOW) for the valve's assigned tanks.  
3. **Apply Delta Vector**: Use predefined rules to get the delta vector for the valve and comparison case.  
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.  
5. **Output Result**: Return the updated tank levels after processing the valve action.  

## Retrieved Lessons
- **V1 (A/B comparison)**:  
  - **HIGH (A > B)**: Delta `[1, 0, 1, 0]` (A and C increase by 1).  
  - **EQUAL (A = B)**: Delta `[0, +1, 0, 0]` (B increases by 1).  
  - **LOW (A < B)**: Delta `[-1, +1, 0, 0]` (A decreases by 1, B increases by 1).  
- **V2 (B/C comparison)**:  
  - **LOW (B < C)**: Delta `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
  - **HIGH (B > C)**: Delta `[0, +1, 0, +1]` (B increases by 1, D increases by 1).  
- **V3 (C/D comparison)**:  
  - **HIGH (C > D)**: Delta `[1, 0, +1, 0]` (A and C increase by 1).  
  - **EQUAL (C = D)**: Delta `[0, 0, 0, +1]` (D increases by 1).  

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve (V1 in this case).  
2. **Compare Tanks**:  
   - For V1, compare A (10) and B (6). Since A > B, the comparison case is **HIGH**.  
3. **Apply Delta Vector**:  
   - Use the delta vector for V1 and HIGH: `[1, 0, 1, 0]`.  
4. **Update Tanks**:  
   - A: `max(0, 10 + 1) = 11`  
   - B: `max(0, 6 + 0) = 6`  
   - C: `max(0, 4 + 1) = 5`  
   - D: `max(0, 8 + 0) = 8`  
5. **Output Result**: Final tank levels `[11, 6, 5, 8]`.  

## Cautions
- Assumes the rule table is available and consistent with the benchmark's specifications.  
- Clamping to zero is always applied, even if only two tanks are involved in the valve's comparison.  
- No commands are executed; this skill only performs state calculations.  
- For unresolved cases (e.g., V2 HIGH with conflicting deltas), further evidence is required.