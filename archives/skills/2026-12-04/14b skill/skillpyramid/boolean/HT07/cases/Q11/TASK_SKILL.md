# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on company policy rules, evaluating conditions in a specific order.

## Possible Strategies
Evaluate conditions in the order: a (early meeting), d (late arrival), e (first visit). Select the hotel corresponding to the first true condition. If all conditions are false, use the default hotel.

## Retrieved Lessons
- HT-ht07-h08: Early morning meetings (a=true) map to Songting Hotel
- HT-ht07-h16: Three+ consecutive nights (c=true) maps to Qinglan Hotel
- HT-ht07-h15: Three+ nights (c=true) maps to Yunbo Hotel

## Execution Checklist
1. Parse trip details:
   - Check-in date and arrival time
   - Meeting time on the day after check-in
   - Travel method (flight, train, etc.)
   - Number of travelers
   - Whether this is the lead guest's first visit

2. Evaluate conditions in order:
   - **Condition a**: Is the first meeting strictly before 09:00 on the day after check-in? (True: 08:45)
   - **Condition d**: Is arrival at or after 22:00 on the check-in date? (True: 00:20 next day)
   - **Condition e**: Is this the lead guest's first visit? (True)

3. Map first true condition to hotel:
   - **a = true**: Select Songting Hotel
   - **d = true**: Select Qinglan Hotel
   - **e = true**: Select Yunbo Hotel
   - **All false**: Default to Qinglan Hotel

4. Confirm no higher-priority conditions (b, c, f) override the selection:
   - **b = false** (flight, not train)
   - **c = true** (4 nights, but not part of evaluated conditions)
   - **f = false** (only lead guest traveling)

## Cautions
- Ensure condition evaluation order is strictly followed (a → d → e)
- Verify arrival time cutoff for condition d (22:00 on check-in date)
- Confirm that only the lead guest traveling affects condition f
- Do not apply condition c (three-night stay) unless explicitly part of the three evaluated conditions

Current observations and environment feedback always override this skill.