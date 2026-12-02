# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a (meeting time), b (intercity transport), c (booking nights), d (arrival time), e (first visit), and f (group size) in strict order. The first true condition determines the hotel selection, or defaults to Qinglan Hotel if all are false.

## Possible Strategies
1. Evaluate conditions in order: a > b > c > d > e > f.
2. Select the hotel mapped to the first true condition.
3. Default to Qinglan Hotel if all conditions are false.

## Retrieved Lessons
- **Condition-evaluation-process**: Ensures strict condition ordering (a > b > c > d > e > f) and prioritizes the first true condition.
- **Hotel-selection-condition-a**: Maps condition a (meeting before 09:00) to Songting Hotel.
- **HT-ht07-h14**: Maps condition b (train arrival) to Hechuan Hotel.
- **HT-ht07-h16**: Overrides for conditions c (3+ nights) and d (arrival after 22:00) to Yunbo Hotel and Qinglan Hotel, respectively.

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the day after check-in?  
   - **Yes**: Select **Songting Hotel** (mapped to condition a).  
   - **No**: Proceed to condition b.  
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - **Yes**: Select **Hechuan Hotel** (mapped to condition b).  
   - **No**: Proceed to condition c.  
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - **Yes**: Select **Yunbo Hotel** (override for condition c).  
   - **No**: Proceed to condition d.  
4. **Check condition d**: Is the arrival at or after 22:00 on the check-in date?  
   - **Yes**: Select **Qinglan Hotel** (override for condition d).  
   - **No**: Proceed to condition e.  
5. **Check condition e**: Is this the lead guest's first visit to the destination?  
   - **Yes**: Select **Qinglan Hotel** (default if no prior conditions match).  
   - **No**: Proceed to condition f.  
6. **Check condition f**: Are there at least two people on the trip?  
   - **Yes**: Select hotel mapped to condition f (not defined in this task).  
   - **No**: Default to **Qinglan Hotel**.  

## Cautions
- **Strict condition order**: Conditions must be evaluated in a > b > c > d > e > f. Prioritizing conditions incorrectly may lead to wrong hotel selection.  
- **Default fallback**: If all conditions are false, Qinglan Hotel is selected.  
- **Overrides for c and d**: If conditions c or d are true, their overrides take precedence over default logic.  
- **No action space commands**: This skill provides decision logic, not executable commands. Adjust based on environment feedback.  

Current observations and environment feedback always override this skill.