# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting time), b (intercity transport), and c (consecutive nights) in sequence. 
2. **Apply First True Condition**: If any condition is true, select the hotel associated with that condition. 
3. **Default Rule**: If all a, b, c are false, use the default (Songting Hotel). 
4. **Adjust for First Visit**: When the lead guest is visiting for the first time (e = true), exclude Yunbo Hotel. 

## Retrieved Lessons
- **HT-ht04-h10**: When e = true and a = false, exclude Yunbo Hotel. 
- **condition-evaluation-hotel-selection**: Conditions must be evaluated in strict order (a → b → c). 
- **HT-ht04-h20**: Default is Songting Hotel when a, b, and c are all false. 
- **HT-ht04-h17**: Meeting time after 09:00 (a = false) rules out Songting Hotel. 

## Execution Checklist
1. **Check Meeting Time (Condition a)**: 
   - If the first meeting starts before 09:00 (e.g., 08:59), condition a is true. 
   - If the meeting starts at 09:30 or later, condition a is false. 
2. **Verify Intercity Transport (Condition b)**: 
   - If the lead guest arrives by flight or car, condition b is false. 
   - If arriving by train, condition b is true. 
3. **Confirm Consecutive Nights (Condition c)**: 
   - If the stay spans at least three consecutive nights, condition c is true. 
4. **Apply First-Visit Adjustment (e)**: 
   - If e = true (first visit), exclude Yunbo Hotel. 
5. **Default Rule**: 
   - If all a, b, c are false, select Songting Hotel. 

## Cautions
- **Strict Condition Order**: Always evaluate a → b → c in sequence. 
- **Exclude Yunbo for First Visits**: When e = true and a = false, avoid selecting Yunbo Hotel. 
- **Flight Arrival Rule**: Flight or car arrivals (b = false) exclude train-specific hotels. 
- **Default Only When Necessary**: Use Songting Hotel only when all a, b, c are false. 

Current observations and environment feedback always override this skill.