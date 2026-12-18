# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting time), b (intercity transport type), and c (booking duration) in sequence. The first true condition determines the hotel.
2. **Default Fallback**: If all a, b, c are false, use the default option determined by d, e, f (arrival time, first visit, group size).

## Retrieved Lessons
- **Condition Priority**: Conditions are evaluated strictly in order (a → b → c). The first true condition overrides subsequent ones.
- **Train Arrival (b)**: When the lead guest arrives via train (b = true), prioritize this condition. Historical data suggests this may align with specific hotels, though exact mappings are not explicitly defined.
- **Default Considerations**: When all primary conditions (a, b, c) are false, the default depends on d, e, f. In this case, d (arrival after 22:00) is true, e (first visit) is false, and f (group size ≥ 2) is true.

## Execution Checklist
1. **Check Condition a**: Is the meeting strictly before 09:00 on the day after check-in?  
   - **Answer**: No (meeting at 14:00).  
2. **Check Condition b**: Is the lead guest's final intercity leg a train?  
   - **Answer**: Yes (high-speed train).  
3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - **Answer**: No (one night).  
4. **Evaluate Default**: Since b is true, use its mapping. Historical data suggests train arrival (b) may align with **Qinglan Hotel** (based on exclusion of other options in similar scenarios).  

## Cautions
- **Condition Mapping Uncertainty**: Exact hotel assignments for conditions like b are not explicitly defined in retrieved skills, requiring inference from excluded options.
- **Default Ambiguity**: If all a, b, c were false, the default would depend on d, e, f, but this scenario does not apply here.  
- **Prioritize Train Arrival**: Since b is true and no direct mapping exists, rely on historical patterns (e.g., Qinglan Hotel) for decision-making.

Current observations and environment feedback always override this skill.