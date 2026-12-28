# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's train arrival and trip conditions, prioritizing condition b (train arrival) when applicable.

## Possible Strategies
Evaluate conditions a, b, c, d, e, f in sequence. If condition b (train arrival) is true, select Yunbo Hotel. Otherwise, check subsequent conditions and use the default.

## Retrieved Lessons
- **hotel-selection-train-arrival**: Select Yunbo Hotel for train arrival (condition b is true).
- **HT-ht01-h06**: Use condition b (train arrival) to override other conditions.
- **select-yunbo-on-train**: Train arrival → Yunbo Hotel.

## Execution Checklist
1. **Check condition b**:  
   - Final intercity leg is a high-speed train → **true**.  
   - Select **Yunbo Hotel** as per the train arrival rule.  

2. **Verify other conditions (a, c, d, e, f)**:  
   - **Condition a**: Meeting at 14:00 (after 09:00) → **false**.  
   - **Condition c**: Only one night booked → **false**.  
   - **Condition d**: Arrival at 20:40 (before 22:00) → **false**.  
   - **Condition e**: First visit → **true**.  
   - **Condition f**: 3 travelers → **true**.  

3. **Apply priority rules**:  
   - Since condition b is true, it takes precedence over other conditions.  
   - No conflicting rules from other conditions (a, c, d) apply.  

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- If condition b is true, it overrides other conditions even if they are also true.  
- Ensure the trip duration (one night) does not conflict with condition c, but condition b takes priority.  
- Always verify the lead guest's first visit (e) and group size (f) if they influence the default.  

Current observations and environment feedback always override this skill.