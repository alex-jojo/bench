# Hotel Selection with Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a, b, and c in order. If all are false, use the default option.

## Possible Strategies
1. Evaluate condition `a` (meeting before 09:00 on check-in day) first.
2. If `a` is true, select **Hechuan Hotel** (as per `hotel-selection-for-condition-a` and `ht-ht11-h15`).
3. If `a` is false, evaluate condition `b` (train arrival). If true, select **Hechuan Hotel** (as per `train-arrival-hotel-selection`).
4. If both `a` and `b` are false, evaluate condition `c` (three consecutive nights). If true, use the mapped hotel.
5. If all conditions are false, use the default option (e.g., **Yunbo Hotel** if no exclusions apply).

## Retrieved Lessons
- **Condition `a` priority**: When a meeting starts strictly before 09:00 (e.g., 08:45), select **Hechuan Hotel** (from `hotel-selection-for-condition-a` and `ht-ht11-h15`).
- **Train arrival rule**: If the lead guest arrives by train (condition `b = true`), select **Hechuan Hotel** (from `train-arrival-hotel-selection`).
- **Exclusion rule**: Ensure **Yunbo Hotel** is excluded if condition `a` is true (from `hotel-selection-with-condition-a-exclusion`).

## Execution Checklist
1. **Check condition `a`**:  
   - Is the first meeting on the day after check-in strictly before 09:00?  
     - **Yes** → Select **Hechuan Hotel**.  
     - **No** → Proceed to condition `b`.  
2. **Check condition `b`**:  
   - Is the lead guest's final intercity leg a train (e.g., high-speed or conventional)?  
     - **Yes** → Select **Hechuan Hotel**.  
     - **No** → Proceed to condition `c`.  
3. **Check condition `c`**:  
   - Does the booking cover at least three consecutive nights?  
     - **Yes** → Use mapped hotel (e.g., **Songting Hotel** if applicable).  
     - **No** → Use default option.  
4. **Default**: If all conditions are false, select **Yunbo Hotel** (unless exclusions apply).

## Cautions
- **Condition order**: Always evaluate `a` > `b` > `c` strictly.  
- **Exclusion rule**: Exclude **Yunbo Hotel** if condition `a` is true.  
- **Arrival timing**: For condition `d`, 00:20 on the day after check-in is **after** 22:00 on the check-in date (so `d = true`), but this is not part of the three ordered conditions.  
- **Single traveler**: Since only the lead guest is traveling, condition `f` is false and does not override.  

Current observations and environment feedback always override this skill.