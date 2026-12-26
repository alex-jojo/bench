# Predict Tanks After Valve V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening valve V2, based on the comparison between tanks B and C.

## Possible Strategies
1. Identify the assigned tanks for V2 (B and C).  
2. Determine the comparison result (HIGH, EQUAL, or LOW) between B and C.  
3. Apply V2's fixed effect based on the comparison:  
   - If B > C (HIGH): B decreases by 1, C increases by 1.  
   - If B = C (EQUAL): B and C both increase by 1.  
   - If B < C (LOW): D increases by 1, B and C remain unchanged.  
4. Apply all changes simultaneously to the tanks.  
5. Clamp any tank level below zero to zero.  

## Retrieved Lessons
- **valve-effect-determination-based-on-tank-comparison**: Uses comparison between assigned tanks to determine valve effects. For V2 (B/C), HIGH triggers B-1 and C+1.  

## Execution Checklist
- **Compare B and C**: Verify B (9) > C (1) → HIGH.  
- **Apply V2 effect**: B → 9-1=8, C → 1+1=2.  
- **Update all tanks**: A and D remain unchanged → [7, 8, 2, 8].  
- **Clamp values**: No tanks below zero → final levels valid.  

## Cautions
- Effects depend on benchmark-specific rules (not provided here).  
- Only V2 is active; other valves have no impact.  
- Conflicting or untested cases (e.g., V2 LOW effect on D) are not addressed here.  
- Current observations and environment feedback always override this skill.