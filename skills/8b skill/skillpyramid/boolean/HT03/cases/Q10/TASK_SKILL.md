# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel by evaluating conditions a (meeting time), c (trip duration), d (arrival time), e (first visit), and f (party size) in priority order. If all are false, default to Qinglan Hotel.

## Possible Strategies
1. Check if the first meeting after check-in starts strictly before 09:00 (condition `a`).
2. If `a` is true, select **Hechuan Hotel** (mapped to condition `a`).
3. If `a` is false, check if the booking covers at least three consecutive nights (condition `c`).
4. If `c` is true, select **Yunbo Hotel** (mapped to condition `c`).
5. If `c` is false, check if arrival is at or after 22:00 on the check-in date (condition `d`).
6. If `d` is true, select **Yunbo Hotel** (mapped to condition `d`).
7. If `d` is false, check if this is the lead guest's first visit (condition `e`).
8. If `e` is true, select **Songting Hotel** (mapped to condition `e`).
9. If `e` is false, check if at least two people are on the trip (condition `f`).
10. If `f` is true, select **Hechuan Hotel** (mapped to condition `f`).
11. If all conditions are false, default to **Qinglan Hotel**.

## Retrieved Lessons
- **Condition-a-hechuan-hotel**: Maps `a` (meeting before 09:00) to **Hechuan Hotel**.
- **Condition-b-yunbo-hotel**: Maps `b` (train arrival) to **Yunbo Hotel**.
- **HT-ht03-h11**: Maps `d` (arrival after 22:00) to **Yunbo Hotel**.
- **HT-ht03-h10**: Maps `e` (first visit) and `b` (train arrival) to **Songting Hotel**.
- **Condition-evaluation-workflow**: Prioritizes `a` → `c` → `d` → `e` → `f`.

## Execution Checklist
1. **Check condition `a`**: First meeting at 08:59 → `a = true`.
   - Select **Hechuan Hotel** (mapped to `a`).
2. **Verify priority**: `a` takes precedence over other conditions.
3. **Confirm no conflicting conditions**: `b`, `c`, `d`, `e`, `f` are false or irrelevant.
4. **Final selection**: **Hechuan Hotel** is selected as the contract hotel.

## Cautions
- **Condition `a` overrides all other conditions** if true.
- **Arrival time must be strictly compared** to 22:00 cutoff.
- **Only the first true condition is used** for selection.
- **Default to Qinglan Hotel** only if all conditions are false.
- **Train arrival (`b`)** is relevant but secondary to `a`.

Current observations and environment feedback always override this skill.