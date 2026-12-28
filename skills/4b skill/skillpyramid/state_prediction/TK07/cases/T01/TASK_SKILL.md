# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve (V1: A/B, V2: B/C, V3: C/D) based on the comparison of its assigned tanks (HIGH, EQUAL, LOW) and apply fixed delta vectors to all four tanks.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is specified (V1, V2, or V3).  
2. **Compare Assigned Tanks**: Use the current levels of the two tanks controlled by the valve to determine the comparison case (HIGH, EQUAL, LOW).  
3. **Retrieve Delta Vector**: Apply the valve’s rules to get the delta vector for the comparison case.  
4. **Apply Delta**: Update all four tanks using the delta vector: `next_state[i] = max(0, before[i] + delta[i])`.  
5. **Clamp to Zero**: Ensure no tank level drops below zero.  

## Retrieved Lessons
- **V2 (B/C) HIGH**: Delta = `[0, 0, -1, 0]` (confirmed in multiple trajectories).  
- **Comparison Logic**: HIGH means left tank > right tank (e.g., B > C).  
- **Delta Application**: Changes apply to all four tanks simultaneously, even if the valve is assigned to only two.  

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve (V2 in this case).  
2. **Compare Tanks**: For V2, compare B (4) and C (1). Since 4 > 1, the comparison is **HIGH**.  
3. **Retrieve Delta**: Use the rule for V2 HIGH: `[0, 0, -1, 0]`.  
4. **Apply Delta**:  
   - A: 6 + 0 = 6  
   - B: 4 + 0 = 4  
   - C: 1 + (-1) = 0  
   - D: 5 + 0 = 5  
5. **Clamp Values**: All values are non-negative, so no changes are needed.  

## Cautions
- Assumes delta vectors are fixed and correctly retrieved from rules.  
- If the comparison case is unresolved (e.g., EQUAL or LOW for V2), the skill may fail.  
- Trajectory data may contain inconsistencies (e.g., unexpected changes to unassigned tanks).  
- Always verify delta vectors against the provided rules and trajectories.