# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy by evaluating conditions a → c → d → e → f in priority order. Selects the hotel associated with the first true condition, defaulting to Qinglan Hotel if all conditions are false.

## Possible Strategies
1. Evaluate condition `a` (meeting starts strictly before 09:00 on the day after check-in) first.
2. If `a` is true, select **Hechuan Hotel** (mapped to condition `a`).
3. If `a` is false, evaluate condition `c` (booking covers at least three consecutive nights).
4. If `c` is true, select **Yunbo Hotel** (mapped to condition `c`).
5. If `c` is false, evaluate condition `d` (arrival at or after 22:00 on check-in date).
6. If `d` is true, select **Yunbo Hotel** (mapped to condition `d`).
7. If `d` is false, evaluate condition `e` (first visit to destination city).
8. If `e` is true, select **Songting Hotel** (mapped to condition `e`).
9. If `e` is false, evaluate condition `f` (at least two people on the trip).
10. If `f` is true, select **Hechuan Hotel** (mapped to condition `f`).
11. If all conditions are false, default to **Qinglan Hotel**.

## Retrieved Lessons
- **Condition-a-hechuan-hotel**: Maps condition `a` to Hechuan Hotel.
- **Condition-b-yunbo-hotel**: Maps condition `b` (train arrival) to Yunbo Hotel, but `a` takes precedence.
- **HT-ht03-h10**: Maps `e` and `b` to Songting Hotel, but `e` is false here.
- **Condition-evaluation-workflow**: Ensures conditions are evaluated in priority order `a → c → d → e → f`.

## Execution Checklist
- **Check condition `a`**: Meeting starts at 08:59 (true) → Select **Hechuan Hotel**.
- **Verify no higher-priority conditions**: `a` is true, so no need to evaluate `b`, `c`, etc.
- **Confirm party size**: At least two people (true) → If `a` were false, `f` would trigger Hechuan Hotel.
- **Default fallback**: Only applies if all conditions are false.

## Cautions
- **Condition `a` takes precedence**: Even if `b` (train arrival) is true, `a` overrides it.
- **Arrival time (`d`)**: 21:59 is before 22:00 → `d` is false.
- **First visit (`e`)**: Lead guest has visited before → `e` is false.
- **Party size (`f`)**: True, but only relevant if `a` is false.
- **Default selection**: Only applies if all conditions (a, c, d, e, f) are false.

Current observations and environment feedback always override this skill.