# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the company's travel policy by evaluating the priority conditions in order and applying the first applicable rule.

## Possible Strategies
Evaluate conditions a (meeting timing), b (train arrival), and c (stay duration) in sequence. If none are true, use the default. Specialized rules (e.g., train-arrival-late-check-in) override when applicable.

## Retrieved Lessons
- **train-arrival-late-check-in**: Applies when train arrival (b) and late check-in (d) are both true, selecting Yunbo Hotel.
- **HT-ht11-h07**: Selects Yunbo Hotel when train arrival (b) and late check-in (d) are true.
- **HT-ht11-h10**: Selects Hechuan Hotel when three-night stay (c) is true, unless train arrival and late check-in are true.
- **hotel-selection-based-on-condition-priority**: Evaluates conditions in order (a → b → c → d) and delegates to specialized skills when applicable.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - **False** (meeting at 14:00).  
2. **Check condition b**: Lead guest arrives by train (high-speed or conventional).  
   - **True** (high-speed train).  
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **False** (one night).  
4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - **False** (arrival at 20:40).  
5. **Apply specialized rule for condition b**:  
   - Since condition b is true but condition d is false, use the default rule for condition b.  
   - **Default rule for condition b**: Select Hechuan Hotel (as per HT-ht11-h15 when condition a is false and b is true).  

## Cautions
- Ensure conditions are evaluated in strict priority order (a → b → c → d).  
- Verify arrival times and meeting schedules accurately.  
- If condition b is true but condition d is false, default to Hechuan Hotel unless overridden by other rules.  
- Always prioritize the first true condition in the sequence.  
- Current observations and environment feedback always override this skill.