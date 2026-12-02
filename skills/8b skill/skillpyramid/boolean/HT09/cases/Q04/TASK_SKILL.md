# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on standardized condition evaluation logic for business trips, considering the lead guest's travel details and trip characteristics.

## Possible Strategies
Evaluate conditions a (meeting time), b (intercity transport type), and c (stay duration) in order. If none are true, apply default logic. Prioritize conditions that align with the trip's specific details, such as first-time visit and arrival timing.

## Retrieved Lessons
- **ht-ht09-h19**: Selects Yunbo Hotel when the lead guest's first visit (fact e) is true.
- **ht-ht09-h12**: Selects Yunbo Hotel when train arrival (b) and three consecutive nights (c) are true.
- **ht-ht09-h05**: Selects Songting Hotel when arrival is at or after 22:00 (condition d).
- **ht-ht09-h17**: Selects Yunbo Hotel when meeting starts before 09:00 (condition a).

## Execution Checklist
1. **Evaluate condition a**: Check if the first meeting starts strictly before 09:00 on the day after check-in.  
   - *Result*: False (meeting starts at 09:30).

2. **Evaluate condition b**: Determine if the lead guest's final intercity leg is by train.  
   - *Result*: False (arrival is via flight).

3. **Evaluate condition c**: Confirm if the booking covers at least three consecutive nights.  
   - *Result*: True (stay is 3 nights).

4. **Apply condition c logic**: Since condition c is true, check for associated hotel mapping.  
   - *Note*: No direct mapping exists for condition c alone, but the lead guest's first visit (fact e) is true.  
   - *Action*: Use the first-time visitor override (ht-ht09-h19) to select **Yunbo Hotel**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).  
- Flight arrival (b=false) overrides train-based logic.  
- First-time visit (fact e) takes precedence if no conditions a–c are true.  
- Ensure alignment with company policy for first-time visitors and stay duration.