# Hotel Selection Based on Priority Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on trip conditions and priority rules, considering meeting time, arrival method, stay duration, and first-visit status.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time) → b (train arrival) → c (stay duration) → d (arrival time cutoff).
2. Use the first true condition's associated hotel. If none apply, default to the most appropriate option based on first visit and group size.

## Retrieved Lessons
- **hotel-selection-condition-priority**: Prioritizes condition a (meeting time) and b (train arrival) when applicable.
- **HT-ht08-h19**: Selects Hechuan Hotel if condition a (meeting before 09:00) and condition e (first visit) are true.
- **HT-ht08-h20**: Prioritizes condition d (arrival after 22:00) when applicable, but only if earlier conditions are false.

## Execution Checklist
1. **Check condition a**: Is the meeting start time strictly before 09:00 on the day after check-in?  
   - **Yes**: Select **Hechuan Hotel** (condition a is true and first visit is confirmed).
   - **No**: Proceed to check condition b.

2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - **Yes**: Select **Yunbo Hotel** (train arrival overrides other conditions).
   - **No**: Proceed to check condition c.

3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - **Yes**: Select **Songting Hotel**.
   - **No**: Proceed to check condition d.

4. **Check condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - **Yes**: Select **Qinglan Hotel**.
   - **No**: Use the default (Qinglan Hotel if all conditions are false).

## Cautions
- **Condition order matters**: Always evaluate a → b → c → d in sequence. Condition a (meeting time) takes precedence over b (train arrival).
- **First-visit status**: If condition e (first visit) is true and condition a is met, Hechuan Hotel is prioritized.
- **Arrival time cutoff**: If condition d is true, it overrides earlier conditions but only if they are false.
- **Group size**: Condition f (at least two travelers) is always true in this case, so no action is needed.

Current observations and environment feedback always override this skill.