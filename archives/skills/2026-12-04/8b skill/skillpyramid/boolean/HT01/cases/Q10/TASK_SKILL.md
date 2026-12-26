# Hotel Selection for Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects Qinglan Hotel when the lead guest arrives via train (condition `b = true`) and meets the company's travel policy conditions.

## Possible Strategies
1. Evaluate conditions in priority order (a > b > c > d)
2. Check if lead guest arrives via train (condition b)
3. Confirm meeting time (condition a) and stay duration (condition c)
4. Validate arrival time (condition d) and first visit status (condition e)
5. Apply hotel selection based on first true condition

## Retrieved Lessons
- When condition `b = true` (train arrival), Qinglan Hotel is selected per hotel-selection-train-arrival
- Train arrival overrides lower-priority conditions due to evaluation priority
- Must respect strict condition order (a > b > c > d) per HT-ht01-h13
- Default selection only applies when all conditions are false

## Execution Checklist
- Verify lead guest's intercity transport is a train (b = true)
- Confirm meeting starts at 09:10 (a = false)
- Check stay duration of 5 nights (c = true)
- Validate arrival time of 21:15 (d = false)
- Confirm first visit status (e = true)
- Ensure single traveler (f = false)
- Apply Qinglan Hotel selection due to condition b priority

## Cautions
- Do not override condition evaluation order
- Ensure train arrival status is confirmed
- Verify all conditions are checked before default selection
- Maintain priority order (a > b > c > d) for accurate selection

Current observations and environment feedback always override this skill.