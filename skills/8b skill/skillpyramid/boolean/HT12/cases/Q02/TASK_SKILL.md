# Condition Priority Hotel Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. Evaluate conditions in strict priority order (a → b → c).
2. Select the hotel corresponding to the first true condition.
3. Apply the default selection (Qinglan Hotel) if all conditions are false.

## Retrieved Lessons
- **condition-priority-hotel-assignment**: Use ordered condition evaluation with default fallback. Conditions must be evaluated in fixed priority order (a → b → c). No condition overrides earlier conditions in the sequence. Default selection (Qinglan Hotel) is only used when all primary conditions (a-c) are false.

## Execution Checklist
- **Check condition a**: Is the meeting starting strictly before 09:00 on the day after check-in?  
  - **Yes**: Select hotel mapped to condition a (e.g., Songting Hotel).  
  - **No**: Proceed to condition b.  
- **Check condition b**: Is the lead guest's intercity leg a train?  
  - **Yes**: Select hotel mapped to condition b (e.g., Yunbo Hotel).  
  - **No**: Proceed to condition c.  
- **Check condition c**: Does the booking cover at least three consecutive nights?  
  - **Yes**: Select hotel mapped to condition c (e.g., Hechuan Hotel).  
  - **No**: Apply default selection (Qinglan Hotel).  

## Cautions
- Assumes condition-to-hotel mapping exists; requires accurate timing and trip details.  
- Conditions must be evaluated in fixed priority order (a → b → c).  
- Hotel-specific mappings are defined in implementing skills, but conflicting mappings (e.g., a → Songting, Qinglan, or Hechuan) are resolved via priority order and feedback.  
- Current observations and environment feedback always override this skill.  

Current observations and environment feedback always override this skill.