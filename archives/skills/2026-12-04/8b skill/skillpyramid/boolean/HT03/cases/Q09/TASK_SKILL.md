# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the trip itinerary by evaluating conditions a (meeting time), c (trip duration), d (arrival time), e (first visit), and f (party size) in priority order. Choose the hotel mapped to the first true condition or default to Qinglan Hotel if all conditions are false.

## Possible Strategies
1. Check if condition `a` (meeting before 09:00) is true
2. If false, verify condition `c` (3 consecutive nights)
3. If false, confirm condition `d` (arrival at or after 22:00)
4. If false, check condition `e` (first visit)
5. If false, verify condition `f` (at least two people)
6. If all false, default to Qinglan Hotel

## Retrieved Lessons
- **HT-ht03-h10**: Select Songting Hotel when `e = true` (first visit) and `b = true` (train arrival)
- **HT-ht03-h11**: Select Yunbo Hotel when `d = true` (arrival at 22:00 or later)
- **condition-evaluation-workflow**: Prioritize conditions in order `a → c → d → e → f`

## Execution Checklist
1. **Check condition `a`**: Meeting starts at 09:00 → **false** (09:00 is not strictly before 09:00)
2. **Check condition `c`**: Booking covers 3 consecutive nights → **true**
   - *Select hotel mapped to condition `c` (no direct mapping available)*
3. **Check condition `d`**: Arrival at 22:00 → **true** (arrival time matches cutoff)
   - *Select Yunbo Hotel per HT-ht03-h11*
4. **Check condition `e`**: Lead guest's first visit → **true**
   - *Select Songting Hotel per HT-ht03-h10*
5. **Check condition `f`**: At least two people → **true**
   - *Select hotel mapped to condition `f` (no direct mapping available)*
6. **Default**: All conditions false → Select Qinglan Hotel

## Cautions
- Conditions must be evaluated in strict priority order (`a → c → d → e → f`)
- Ensure all facts (a, c, d, e, f) are validated against the itinerary
- No direct mapping for condition `c` or `f` in retrieved skills
- Default applies only when all conditions are false
- Verify arrival time cutoff (22:00) is correctly enforced
- Condition `e` and `b` (train arrival) are strong indicators for Songting Hotel

Current observations and environment feedback always override this skill.