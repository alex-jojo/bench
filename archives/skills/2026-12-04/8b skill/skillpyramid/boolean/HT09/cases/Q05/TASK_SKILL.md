# Hotel Selection Policy for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on standardized condition evaluation order (a → b → c) and trip characteristics, ensuring compliance with company travel policies.

## Possible Strategies
1. Evaluate conditions in strict order: a (meeting time), b (arrival transport), c (stay duration)
2. Use condition-specific mappings:
   - Condition a (meeting before 09:00): Yunbo Hotel (ht-ht09-h17)
   - Condition b (train arrival) + c (3 nights): Yunbo Hotel (ht-ht09-h12)
   - Condition d (arrival ≥22:00): Songting Hotel (ht-ht09-h05)
   - Condition e (first visit): Yunbo Hotel (ht-ht09-h19)
   - Default: Hechuan Hotel (implicitly defined)
3. Prioritize condition a when true, as it takes precedence in evaluation order

## Retrieved Lessons
- Condition a (meeting before 09:00) triggers Yunbo Hotel selection (ht-ht09-h17)
- Train arrival (b) combined with 3-night stay (c) also selects Yunbo Hotel (ht-ht09-h12)
- Arrival after 22:00 (d) selects Songting Hotel (ht-ht09-h05)
- First-time visitors (e) use Yunbo Hotel (ht-ht09-h19)
- Default selection is Hechuan Hotel when all conditions fail

## Execution Checklist
1. Confirm meeting time: 08:59 (condition a = true)
2. Verify arrival transport: conventional passenger train (condition b = true)
3. Check stay duration: 3 consecutive nights (condition c = true)
4. Evaluate arrival time: 21:59 (condition d = false)
5. Confirm first visit: false (condition e = false)
6. Check party size: 2 travelers (condition f = true)

## Cautions
- Condition a takes precedence over b and c
- Arrival time cutoffs are local to the destination
- Default selection (Hechuan Hotel) only applies if all conditions fail
- Train arrival (b) only triggers specific logic when combined with 3-night stay (c)

Current observations and environment feedback always override this skill.