# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's travel conditions and arrival method, following the company's policy.

## Possible Strategies
Evaluate conditions in order (a, b, c) and apply the first true condition. If none are true, use the default. Conditions include meeting timing, arrival mode, stay duration, and first-time visit.

## Retrieved Lessons
- HT-ht03-h15: If condition a (meeting before 09:00) is true, select Songting Hotel. If condition b (train) is also true, delegate to train-arrival-hotel-selection.
- train-arrival-hotel-selection: If condition b (train) is true, select Hechuan Hotel.
- HT-ht03-h16: If conditions c (three-night stay) and e (first visit) are true, select Hechuan Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - In this case, the meeting starts at 08:30, so **a is true**.  
2. **Check condition b**: Lead guest's final intercity leg is a train (high-speed or conventional).  
   - The planned route is a high-speed train, so **b is true**.  
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The stay is for one night, so **c is false**.  
4. **Check condition d**: Arrival at or after 22:00 on the check-in date.  
   - Arrival is at 23:00, so **d is true**.  
5. **Check condition e**: Lead guest is visiting for the first time.  
   - **e is true**.  
6. **Check condition f**: At least two people on the trip.  
   - **f is true**.  

**Decision Logic**:  
- **Condition a** is true (meeting starts before 09:00), so the first true condition is **a**.  
- However, **condition b** is also true (train arrival), which would delegate to the train-arrival-hotel-selection skill.  
- According to HT-ht03-h15, if **a** is true and **b** is also true, delegate to train-arrival-hotel-selection.  
- The train-arrival-hotel-selection skill selects **Hechuan Hotel**.  

**Final Selection**: Hechuan Hotel.

## Cautions
- Conditions are evaluated in strict order. If **a** is true, it overrides **b** unless explicitly stated otherwise.  
- Train arrival (**b**) only overrides if **a**, **c**, or **d** are false.  
- First-time visit (**e**) and multiple travelers (**f**) influence condition **d** and **e** but are not part of the three conditions.  
- Always verify the selected hotel matches the feedback for the scenario.