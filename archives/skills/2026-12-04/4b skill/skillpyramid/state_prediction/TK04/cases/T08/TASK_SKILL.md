# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening valve V2, given the starting levels and comparison result.

## Possible Strategies
1. Identify that V2 controls tanks B and C.  
2. Use the "EQUAL" comparison to trigger the specified effect for V2.  
3. Apply the effect (B and C increase by 1) simultaneously.  
4. Clamp all levels to zero if negative (though not required here).  

## Retrieved Lessons
- **Valve Effect Rules**: For V2 with EQUAL comparison, B and C both increase by 1.  
- **Simultaneous Changes**: All tank adjustments happen at once.  
- **Clamping**: Negative values are set to zero.  

## Execution Checklist
- **Step 1**: Confirm valve is V2 and comparison is EQUAL.  
- **Step 2**: Identify assigned tanks (B and C).  
- **Step 3**: Apply +1 to B and C.  
- **Step 4**: Verify no negative values (A: 8, B: 10, C: 10, D: 8).  

## Cautions
- Assumes the comparison directly determines the effect.  
- No concrete commands are generated since action_space is empty.  
- Conflicts with other valves are not applicable here.  

Current observations and environment feedback always override this skill.