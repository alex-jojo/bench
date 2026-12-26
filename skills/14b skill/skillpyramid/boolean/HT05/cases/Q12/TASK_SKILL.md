# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel (Songting, Yunbo, Hechuan, Qinglan) for a business trip based on sequential condition evaluation and predefined mappings.

## Possible Strategies
Evaluate conditions in the order **a → b → c → d → e → f**, using the first true condition to determine the hotel. If no conditions apply, use the default (Songting Hotel).

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions must be evaluated in strict order (a > b > c > d > e > f). Each condition maps to a specific hotel via lower-level skills.
- **HT-ht05-h18**: When **a (early meeting)** and **e (first visit)** are true, **Yunbo Hotel** is selected (not Songting).
- **HT-ht05-h07**: If **e (first visit)** and **d (late arrival)** are true, **Hechuan Hotel** is selected.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?  
   - In this case: **Yes** (meeting at 08:30).  
   - If true, select the hotel mapped to **a** (e.g., **Yunbo Hotel** based on HT-ht05-h18).

2. **If a is false**, check **b**: Is the final intercity leg a train (not bus, flight, or car)?  
   - In this case: **Yes** (high-speed train).  
   - If true, select the hotel mapped to **b** (e.g., **Yunbo Hotel** if group size is ≥2).

3. **If b is false**, check **c**: Is the stay ≥3 consecutive nights?  
   - In this case: **No** (1 night).  
   - If true, select the hotel mapped to **c**.

4. **If c is false**, check **d**: Is arrival at or after 22:00 on check-in date?  
   - In this case: **No** (arrival at 19:30).  
   - If true, select the hotel mapped to **d**.

5. **If d is false**, check **e**: Is this the lead guest's first visit?  
   - In this case: **Yes**.  
   - If true, select the hotel mapped to **e** (e.g., **Hechuan Hotel** if arrival is late).

6. **If e is false**, check **f**: Are there ≥2 travelers?  
   - In this case: **Yes**.  
   - If true, select the hotel mapped to **f** (default: **Songting Hotel**).

7. **If all conditions are false**, select **Songting Hotel** as the default.

## Cautions
- **Strict evaluation order**: Always prioritize **a > b > c > d > e > f**. Earlier conditions override later ones.
- **Condition exclusivity**: Each fact (a-f) is used exactly once across the three conditions in the task.
- **Arrival time**: Use local time for comparisons (e.g., 22:00 on check-in date or 00:20 next day).
- **Transportation type**: **b = true** only for trains (high-speed or conventional); flights/coaches invalidate **b**.

Current observations and environment feedback always override this skill.