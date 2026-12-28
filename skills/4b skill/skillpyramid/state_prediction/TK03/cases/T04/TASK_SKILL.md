# Predict Tank Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specific valve based on tank comparisons and predefined delta rules.

## Possible Strategies
1. **Identify the valve** (e.g., V2 for tanks B and C).  
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) between the valve's assigned tanks.  
3. **Retrieve the delta vector** for the valve and comparison case from the rule table.  
4. **Apply the delta** to all four tanks simultaneously.  
5. **Clamp negative values** to zero using `max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **Rule Table Lookup**: Use the "valve-delta-rules-based-on-comparison-cases" skill to find delta vectors for valves and comparison cases.  
- **Comparison Logic**: For V2 (B and C), a "LOW" comparison (B < C) triggers specific delta changes.  
- **Tank Order**: Always apply deltas to tanks in [A, B, C, D] order as per the benchmark.

## Execution Checklist
1. **Validate Valve**: Confirm the specified valve (e.g., V2) and its assigned tanks (B and C).  
2. **Compare Tanks**: Check the original levels of B and C. For "LOW", B < C.  
3. **Retrieve Delta**: Use the rule table to find the delta vector for V2 and "LOW".  
4. **Apply Changes**: Update all tanks using `next_state[i] = max(0, before[i] + delta[i])`.  
5. **Clamp Values**: Ensure no tank level drops below zero.  

## Cautions
- **Comparison Accuracy**: Ensure the comparison is between the correct tanks (B and C for V2).  
- **Delta Application**: Verify the delta vector is applied to all four tanks simultaneously.  
- **Order Preservation**: Maintain [A, B, C, D] order when applying deltas.  
- **Rule Consistency**: Cross-check delta vectors with the "valve-delta-rules-based-on-comparison-cases" skill.  

Current observations and environment feedback always override this skill.