# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a → b → c in order and applying the first true condition or default policy.

## Possible Strategies
1. Check if meeting starts before 09:00 (condition a). If true, select Songting Hotel.
2. If a is false, verify train arrival (condition b). If true, select Hechuan Hotel.
3. If b is false, confirm three-night stay (condition c). If true, select Hechuan Hotel.
4. If all three conditions are false, use the default selection based on arrival time (condition d) and other factors.

## Retrieved Lessons
- **HT-ht11-h20**: Select Hechuan Hotel when lead guest arrives via train (b = true) and no earlier conditions (a/c) are true.
- **HT-ht11-h18**: Hechuan Hotel is selected when train arrival (b = true) and three-night stay (c = true) are both true, but this scenario only requires b to be true.
- **HT-ht11-h02**: Qinglan Hotel is selected if arrival time meets condition d (≥22:00 on check-in date), but this only applies if a, b, and c are false.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00?  
   - **Answer**: False (meeting at 14:00).  
2. **Check condition b**: Lead guest arrives via train?  
   - **Answer**: True (high-speed train).  
3. **Check condition c**: Booking covers at least three consecutive nights?  
   - **Answer**: False (trip covers one night).  
4. **Default condition**: If all a, b, c are false, evaluate condition d.  
   - **Answer**: True (arrival at 00:20 on day after check-in date).  

## Cautions
- **Condition priority**: Always follow a → b → c evaluation order.  
- **Single-night stays**: Overrides three-night logic (c) if b is true.  
- **Arrival time (d)**: Only applies if a, b, and c are false.  
- **Train arrival (b)**: Selects Hechuan Hotel regardless of c if b is the first true condition.  

Current observations and environment feedback always override this skill.