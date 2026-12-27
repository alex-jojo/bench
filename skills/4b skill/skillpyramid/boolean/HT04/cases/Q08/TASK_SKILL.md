# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Condition-based hotel selection for business trips, evaluating six priority conditions to determine the correct hotel contract.

## Possible Strategies
1. Evaluate conditions a-f in order (a, b, c, d, e, f).  
2. Use the first true condition to determine the hotel.  
3. If no conditions are true, select the default hotel (fourth option).  

## Retrieved Lessons
- **HT-ht04-h03**: When the lead guest's final intercity leg is a train (condition b is true), delegate to shared condition evaluation.  
- **HT-ht04-h18**: Train arrival triggers shared condition evaluation logic.  
- **HT-ht04-h07**: Meeting timing (condition a) overrides selection if true.  
- **HT-ht04-h16**: Meeting before 09:00 (condition a) delegates to shared evaluation.  
- **condition-evaluation-hotel-selection**: Shared logic evaluates conditions a-f in strict priority order.  

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - **False** (meeting at 14:00).  
2. **Check condition b**: Final intercity leg is a train.  
   - **True** (high-speed train).  
3. **Check condition c**: Booking covers ≥3 consecutive nights.  
   - **False** (only one night).  
4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - **True** (00:20 next day).  
5. **Check condition e**: First visit to destination.  
   - **False** (guest has visited before).  
6. **Check condition f**: At least two travelers.  
   - **True** (three travelers).  

**First true condition is b (train arrival)**.  

- **Delegate to shared condition evaluation** (HT-ht04-h03/HT-ht04-h18).  
- Shared logic evaluates conditions a-f in order, prioritizing the first true condition.  
- **Condition b is true**, so hotel selection follows its rule.  

## Cautions
- Conditions must be evaluated in strict priority order (a-f).  
- Use the default only if all conditions are false.  
- Verify that the selected hotel matches the trip’s requirements (e.g., arrival time, meeting time, group size).  
- Current observations and environment feedback always override this skill.