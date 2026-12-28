# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's arrival mode and trip details, prioritizing train arrivals over other conditions.

## Possible Strategies
Evaluate conditions in order (a, b, c, d, e, f). If the lead guest arrives by train (condition b is true), select Hechuan Hotel. Otherwise, apply subsequent conditions.

## Retrieved Lessons
- **HT-ht11-h08**: Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b is true).
- **HT-ht11-h06**: Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b) or the booking covers at least three consecutive nights (condition c).
- **HT-ht11-h13**: Uses condition-based selection logic, prioritizing condition a (meeting before 09:00), then conditions b, c, d, e, or f.

## Execution Checklist
1. **Check condition b**: The lead guest's final intercity leg is a high-speed train (true).  
2. **Apply HT-ht11-h08**: Since condition b is true, select **Hechuan Hotel**.  
3. **Verify**: Ensure no earlier conditions (a, c, d, e, f) override this decision.  
   - Condition a (meeting at 14:00) is false.  
   - Condition c (one night stay) is false.  
   - Condition d (arrival at 00:20) is true but is evaluated after b.  
   - Conditions e and f are false.  

## Cautions
- Conditions must be evaluated in strict order.  
- Arrival time and meeting time override other factors when applicable.  
- If condition b is true, Hechuan Hotel is selected regardless of other conditions.  
- The first true condition in the ordered evaluation determines the hotel.  

Current observations and environment feedback always override this skill.