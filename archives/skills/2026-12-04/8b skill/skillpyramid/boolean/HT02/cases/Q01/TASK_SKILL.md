# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on trip conditions (a → b → c priority) and company policy when all four hotels are within budget.

## Possible Strategies
1. Evaluate conditions in strict priority order: **a → b → c**
2. If condition **a** is true (meeting before 09:00 on check-in day after), select **Hechuan Hotel**
3. If condition **b** is true (train arrival) and **a** is false, select **Hechuan Hotel**
4. If condition **c** is true (three consecutive nights) and **a/b** are false, select **Hechuan Hotel**
5. If all conditions are false:
   - Check arrival time (**d**): if ≥22:00, select **Songting Hotel**
   - If first visit (**e**) is true, select **Hechuan Hotel**
   - If group size ≥2 (**f**), select **Yunbo Hotel**
   - Default: select **Qinglan Hotel**

## Retrieved Lessons
- **condition-to-hotel-mapper**: Prioritizes condition **a** (meeting time) over **b** (train arrival) and **c** (stay duration). Selects **Hechuan Hotel** for any true condition in priority order.
- **Time thresholds**: Strictly adheres to 08:59 (true) vs 09:00 (false) for condition **a**. Arrival time (**d**) only influences default logic.
- **Group size**: Condition **f** (≥2 people) defaults to **Yunbo Hotel** when no higher-priority conditions apply.

## Execution Checklist
- **Check condition a**: Is the first meeting strictly before 09:00 on the day after check-in?  
  - Yes → Select **Hechuan Hotel** (condition a true)  
  - No → Proceed to check condition b  
- **Check condition b**: Is the lead guest's final intercity leg a train?  
  - Yes → Select **Hechuan Hotel** (condition b true)  
  - No → Proceed to check condition c  
- **Check condition c**: Is the booking for at least three consecutive nights?  
  - Yes → Select **Hechuan Hotel** (condition c true)  
  - No → Evaluate default logic:  
    - Check arrival time (**d**): Is arrival ≥22:00?  
      - Yes → Select **Songting Hotel**  
      - No → Check if first visit (**e**) is true  
        - Yes → Select **Hechuan Hotel**  
        - No → Check group size (**f**) ≥2  
          - Yes → Select **Yunbo Hotel**  
          - No → Select **Qinglan Hotel** as default  

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c).  
- Arrival time (**d**) only influences default logic when all higher-priority conditions are false.  
- Group size (**f**) and first visit (**e**) only affect default selection.  
- Always verify time thresholds: 08:59 is true for condition **a**, 09:00 is false.  
- Historical data shows **Hechuan Hotel** is most frequently selected when any of a/b/c conditions are true.  

Current observations and environment feedback always override this skill.