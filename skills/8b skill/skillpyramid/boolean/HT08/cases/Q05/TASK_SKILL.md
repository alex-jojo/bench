# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the trip conditions (a, b, c) and company policy, prioritizing the first true condition or default option.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00) → b (train arrival) → c (three consecutive nights)
2. Use the first true condition to determine the hotel
3. If all conditions are false, use the default option

## Retrieved Lessons
- **HT-ht08-h01**: Prioritize train arrival (condition b) when applicable
- **HT-ht08-h17**: Override with Hechuan Hotel for first-time visitors (condition e)
- **hotel-selection-a**: Select Songting Hotel for early meetings (condition a)
- **HT-ht08-h09**: Select Qinglan Hotel for early meetings (condition a)

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the day after check-in?  
   - *Current scenario*: Meeting at 14:00 → **Condition a = false**
2. **Check condition b**: Does the lead guest arrive by train?  
   - *Current scenario*: High-speed train + metro → **Condition b = true**
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - *Current scenario*: One-night trip → **Condition c = false**
4. **Evaluate conditions in order**:  
   - Since **condition b = true**, prioritize train arrival logic
5. **Apply condition b logic**:  
   - Use **HT-ht08-h01** for train arrival scenarios
6. **Verify arrival time (condition d)**:  
   - Arrival at 00:20 on day after check-in → **Condition d = true** (after 22:00 cutoff)
7. **Check group size (condition f)**:  
   - 3 travelers → **Condition f = true**
8. **Final decision**:  
   - **Condition b = true** → Select hotel based on train arrival logic (HT-ht08-h01)

## Cautions
- Conditions must be evaluated in strict order (a → b → c)
- Train arrival (condition b) takes precedence over other conditions
- Verify arrival time against 22:00 cutoff for condition d
- Confirm group size for condition f
- If condition b is true, use HT-ht08-h01 logic to select hotel
- Ensure no direct hardcoded hotel mappings remain

Current observations and environment feedback always override this skill.