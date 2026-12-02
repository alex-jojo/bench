# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions in order (a → b → c → d → e → f) and applying the first true condition.

## Possible Strategies
1. **Check for condition a**: A meeting starts strictly before 09:00 on the day after check-in.  
   - **True** (meeting at 08:30) → Select hotel based on condition a (Songting Hotel, excluding Yunbo if applicable).  
2. **Check for condition b**: Lead guest arrives via train (high-speed train).  
   - **True** (planned route includes high-speed train) → Select Hechuan Hotel.  
3. **Check for condition c**: Booking covers at least three consecutive nights.  
   - **False** (stay is for one night).  
4. **Check for condition d**: Arrival time ≥ 22:00 on check-in date.  
   - **True** (arrival at 23:00) → Select hotel based on condition d (Qinglan Hotel).  
5. **Check for condition e**: First visit to the city.  
   - **True** (lead guest's first visit) → Select hotel based on condition e (Yunbo Hotel).  
6. **Check for condition f**: At least two people on the trip.  
   - **True** (2 travelers) → Select hotel based on condition f (default option).  

## Retrieved Lessons
- **train-arrival-hotel-selection**: Selects Hechuan Hotel when condition b (train arrival) is true.  
- **hotel-selection-for-condition-a**: Excludes Yunbo Hotel if condition a is true.  
- **hotel-selection-delegation**: Delegates to shared condition evaluation logic for consistent decision-making.  

## Execution Checklist
1. **Verify condition a**: Confirm meeting time (08:30) is before 09:00.  
   - **True** → Proceed to condition a logic.  
2. **Evaluate condition b**: Confirm lead guest arrives via train.  
   - **True** → Select Hechuan Hotel (overrides condition a if evaluated first).  
3. **Check condition d**: Confirm arrival time (23:00) ≥ 22:00.  
   - **True** → Select Qinglan Hotel (if condition a is false).  
4. **Check condition e**: Confirm first visit to the city.  
   - **True** → Select Yunbo Hotel (if earlier conditions are false).  
5. **Check condition f**: Confirm group size ≥ 2.  
   - **True** → Use default hotel selection.  

## Cautions
- Conditions are evaluated in strict order (a > b > c > d > e > f).  
- Train arrival (condition b) overrides earlier conditions if evaluated first.  
- Exclude Yunbo Hotel if condition a is true and exclusion rules apply.  
- Default selection is used only if all conditions are false.  

Current observations and environment feedback always override this skill.