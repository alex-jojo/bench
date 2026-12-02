# Hotel Selection for Meeting Before 09:00

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects a hotel based on the priority evaluation of conditions a-f, with specific focus on condition a (meeting before 09:00 next day).

## Possible Strategies
1. Check if the first meeting is strictly before 09:00 on the day after check-in (condition a)
2. Verify intercity transport type (condition b) and other factors
3. Apply condition evaluation priority (a > b > c > d)
4. Use default selection if all conditions are false

## Retrieved Lessons
- When condition a is true (meeting before 09:00), Songting Hotel is selected (confirmed by feedback ruling out Yunbo Hotel)
- Must follow strict priority order (a > b > c > d) for condition evaluation
- Cannot override confirmed mappings for condition a to Songting Hotel
- Requires complete condition evaluation before default selection

## Execution Checklist
- Check meeting time: 08:45 is strictly before 09:00 → condition a = true
- Verify intercity transport: flight + metro → condition b = false
- Check arrival time: 20:40 < 22:00 → condition d = false
- Confirm lead guest's visit status: not first visit → condition e = false
- Check group size: only lead guest → condition f = false
- Since condition a is true and no higher-priority conditions apply, select Songting Hotel

## Cautions
- Assumes condition evaluation order (a > b > c > d) is strictly followed
- Confirmed mapping for condition a to Songting Hotel overrides other potential mappings
- Requires verification that no higher-priority conditions (a) are met
- Default selection only applies when all conditions are false

Current observations and environment feedback always override this skill.