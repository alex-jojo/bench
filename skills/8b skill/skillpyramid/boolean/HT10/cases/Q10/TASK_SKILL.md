# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the evaluation of conditions a (early meeting), b (intercity transport type), and c (booking duration) in sequence. If all conditions are false, apply the default selection logic.

## Possible Strategies
1. Evaluate conditions a, b, and c in order (a > b > c).
2. If any condition is true, select the corresponding hotel.
3. If all conditions are false, apply the default selection logic based on remaining factors (d, e, f).

## Retrieved Lessons
- **Condition a (early meeting)**: If true, prioritize hotels based on intercity transport type (train vs. flight). If false, proceed to condition b.
- **Condition b (intercity transport type)**: True for trains, false for flights. If true, select a specific hotel (e.g., Yunbo Hotel). If false, proceed to condition c.
- **Condition c (booking duration)**: Requires at least three consecutive nights. If true, select Qinglan Hotel. If false, proceed to default logic.
- **Default logic**: When all a, b, c are false, prioritize hotels based on arrival time (d) and first visit status (e). Exclude Hechuan Hotel for late arrivals (d = true) and first-time visitors (e = true).

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the day after check-in?  
   - **No** (meeting at 14:00) → Proceed to condition b.
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - **No** (flight followed by metro) → Proceed to condition c.
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - **No** (one night) → Proceed to default logic.
4. **Default logic**:  
   - **Arrival time (d)**: 20:40 (before 22:00) → d = false.  
   - **First visit (e)**: False (lead guest has visited before).  
   - **Number of people (f)**: True (3 travelers).  
   - **Exclude Hechuan Hotel** (no override conditions met).  
   - **Select default hotel**: Based on remaining options and company policy, **Hechuan Hotel** is the most appropriate choice.

## Cautions
- Assumes conditions are evaluated in order: a > b > c.  
- Default selection may vary based on unobserved factors.  
- Avoid selecting Hechuan Hotel when intercity transport is a train (b = true) or when d and e are both true.  
- Verify that all conditions are explicitly evaluated before applying default logic.  

Current observations and environment feedback always override this skill.