# Condition-Based Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions in a specified priority order (a → b → c) and selecting the corresponding hotel. If all conditions are false, use the default option based on arrival timing, first visit status, or group size.

## Possible Strategies
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. If true, prioritize this condition.
2. **Check Condition b**: Verify if the lead guest arrived via train. If true, select Qinglan Hotel (confirmed by HT-ht06-h10 and HT-ht06-h15).
3. **Check Condition c**: Confirm if the booking covers at least three consecutive nights. If true, use the associated hotel.
4. **Default Rule**: If all conditions (a-c) are false, use the default based on arrival timing (d), first visit status (e), or group size (f).

## Retrieved Lessons
- **Condition b (Train Arrival)**: When the lead guest's intercity leg is a train (`b = true`), the required hotel is **Qinglan Hotel** (HT-ht06-h10, HT-ht06-h15).
- **Condition a (Early Meeting)**: When `a = true` (meeting before 09:00), certain hotels (e.g., Songting, Qinglan) are ruled out, but the exact mapping remains unresolved (HT-ht06-h01, HT-ht06-h12).
- **Group Size and First Visit**: If `f = true` (group ≥2) and `e = false` (not first visit), these factors influence the default selection but are secondary to conditions a-c.

## Execution Checklist
1. **Evaluate Condition a**:  
   - **Input**: Meeting time (08:20) on day after check-in.  
   - **Decision**: `a = true` (08:20 < 09:00).  
   - **Action**: Check if any hotel is explicitly linked to `a`. If not, proceed to condition b.  

2. **Evaluate Condition b**:  
   - **Input**: Lead guest arrived via train.  
   - **Decision**: `b = true`.  
   - **Action**: Select **Qinglan Hotel** (confirmed by HT-ht06-h10 and HT-ht06-h15).  

3. **Verify Conditions c, d, e, f**:  
   - **Input**: 5-night stay (`c = true`), arrival at 23:10 (`d = true`), not first visit (`e = false`), group size ≥2 (`f = true`).  
   - **Action**: These conditions are secondary; prioritize `b` as it has a clear mapping.  

## Cautions
- **Condition Priority**: Always evaluate conditions in order (a → b → c). Even if `a = true`, `b` may override it if its mapping is explicit.  
- **Default Rule**: Only apply if all conditions (a-c) are false. In this case, `a` and `b` are true, so the default is not used.  
- **Ambiguity in Condition a**: If `a = true` but no hotel is explicitly linked, avoid selecting hotels ruled out in historical cases (e.g., Songting, Qinglan).  

Current observations and environment feedback always override this skill.