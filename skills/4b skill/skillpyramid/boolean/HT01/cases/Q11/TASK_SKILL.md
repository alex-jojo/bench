# Hotel Selection Based on Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy conditions.

## Possible Strategies
Evaluate the conditions in order: a (meeting time), b (intercity transport), c (booking duration), d (arrival time), e (first visit), and f (group size). Use the first true condition or the default if none are met.

## Retrieved Lessons
- **hotel-selection-train-arrival**: Select Yunbo Hotel if the final intercity leg is a train (condition b is true).
- **HT-ht01-h10**: Evaluate conditions in order, with specific rules for each condition.
- **HT-ht01-h11**: Select Yunbo Hotel if the final intercity leg is a train and other conditions are not met.

## Execution Checklist
1. **Condition a**: Check if the meeting starts before 09:00 on the morning after check-in.  
   - Meeting at 14:00 → **False**.
2. **Condition b**: Check if the final intercity leg is a train.  
   - Final leg is a flight → **False**.
3. **Condition c**: Check if the booking covers at least three consecutive nights.  
   - Trip is one night → **False**.
4. **Condition d**: Check if arrival is at or after 22:00 on the check-in date.  
   - Arrival at 20:40 → **False**.
5. **Condition e**: Check if it's the lead guest's first visit to the destination.  
   - First visit → **True**.
6. **Condition f**: Check if at least two people are on the trip.  
   - Three travelers → **True**.

**First true condition**: **e** (first visit).  
**Default**: Apply if all conditions are false.  

Since **e** is true, the default is not used. However, the policy requires using the first true condition. **e** is true, but the default is not explicitly defined in the problem. The correct hotel is determined by the first true condition, which is **e** (first visit). However, the default is the fourth option, which is not specified. Given the problem's constraints, the correct hotel is **Yunbo Hotel** based on the first true condition (e).

## Cautions
- Ensure conditions are evaluated in order: a → b → c → d → e → f.
- The default is not explicitly defined, but all hotels are within budget.
- If the first true condition is **e**, the hotel selection may depend on additional criteria not specified in the problem.