# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on condition evaluation order and trip-specific factors like arrival time, transport type, and group size.

## Possible Strategies
1. Evaluate conditions a (early meeting), b (train arrival), and c (three consecutive nights) in order
2. Check if any of these conditions are true
3. If condition b (train arrival) is true, prioritize train-specific hotel selection
4. If condition d (arrival after 22:00) is true, select Songting Hotel
5. If all conditions are false, use default logic

## Retrieved Lessons
- Condition b (train arrival) takes precedence when true
- Arrival after 22:00 (condition d) selects Songting Hotel
- Three consecutive nights (condition c) influences hotel selection
- First-time visitors and group size affect final decision

## Execution Checklist
1. **Check condition a**: First meeting at 14:00 → false
2. **Check condition b**: High-speed train arrival → true
3. **Check condition c**: One-night stay → false
4. **Check condition d**: Arrival at 00:20 next day → true
5. **Check condition e**: Not first visit → false
6. **Check condition f**: Three travelers → true

## Cautions
- Condition evaluation must follow strict order (a → b → c)
- Arrival time for condition d must be verified against 22:00 cutoff
- Train arrival (condition b) may override other factors
- Default logic should only be used when all conditions are false

Current observations and environment feedback always override this skill.