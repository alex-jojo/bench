# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on condition evaluation order and trip-specific facts, ensuring compliance with company travel policies.

## Possible Strategies
1. Evaluate conditions in strict order (a → b → c → d → e → f)
2. Prioritize condition a (early meeting) when true
3. Use train arrival (condition b) as secondary factor
4. Apply three-night stay (condition c) as tertiary check
5. Validate arrival timing (condition d) for late check-in scenarios
6. Confirm first visit status (condition e) for special requirements
7. Verify party size (condition f) for group accommodations

## Retrieved Lessons
- When condition a (meeting before 09:00) is true, select Yunbo Hotel (ht-ht09-h17)
- For three consecutive nights (condition c) with train arrival (condition b), select Yunbo Hotel (ht-ht09-h12)
- Arrival after 22:00 (condition d) triggers Songting Hotel selection (ht-ht09-h05)
- First-time visitors arriving after 22:00 require special consideration (ht-ht09-h04)
- Default logic applies when all conditions fail (ht-ht09-h19)

## Execution Checklist
1. Verify meeting time: 08:59 meets condition a (true)
2. Check intercity arrival: coach (condition b false)
3. Confirm consecutive nights: 3 nights (condition c true)
4. Evaluate arrival timing: 21:59 (condition d false)
5. Confirm first visit: false (condition e false)
6. Verify party size: 2 travelers (condition f true)
7. Apply condition a priority: select Yunbo Hotel

## Cautions
- Condition a takes precedence even if other conditions like c are true
- Avoid selecting Qinglan Hotel for first-time visitors (ht-ht09-h04)
- Ensure strict evaluation order (a → b → c → d → e → f)
- Verify time comparisons: 21:59 is before 22:00 cutoff
- Use Yunbo Hotel for early meetings (condition a) or train arrivals with three nights

Current observations and environment feedback always override this skill.