# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy by evaluating conditions a, b, d, e, f in order, and selecting the hotel corresponding to the first true condition or default policy.

## Possible Strategies
1. Evaluate condition `a` (meeting before 09:00 on day after check-in) first.
2. If `a` is true, select **Hechuan Hotel** (confirmed by condition-a-hechuan-hotel).
3. If `a` is false, evaluate condition `c` (three consecutive nights). Since the trip covers one night, this is false.
4. Evaluate condition `d` (arrival at or after 22:00 on check-in date). Arrival is at 00:20 the day after check-in, which is after 22:00 on the check-in date, so `d` is true.
5. If `d` is true, select **Yunbo Hotel** (confirmed by HT-ht03-h11).
6. If all conditions are false, use the default policy (Songting Hotel for first visit and train arrival, but this does not apply here).

## Retrieved Lessons
- **condition-a-hechuan-hotel**: Maps condition `a` to Hechuan Hotel.
- **HT-ht03-h11**: Selects Yunbo Hotel when condition `d` is true.
- **HT-ht03-h10**: Links first visit and train arrival to Songting Hotel (not applicable here).
- **condition-b-yunbo-hotel**: Selects Yunbo Hotel for train arrivals (not applicable here).

## Execution Checklist
1. **Check condition `a`**: Meeting starts at 08:45 (before 09:00) → `a` is true.
2. **Select Hechuan Hotel** if `a` is true.
3. **If `a` is false**, check condition `c` (trip duration) → false.
4. **Check condition `d`**: Arrival at 00:20 the day after check-in → `d` is true.
5. **Select Yunbo Hotel** if `d` is true.
6. **Default**: If all conditions are false, select Songting Hotel (not applicable here).

## Cautions
- Ensure condition evaluation order is strictly followed (a → c → d → e → f).
- Flight arrivals (b=false) do not trigger Yunbo Hotel selection.
- The trip covers only one night, so condition `c` is false.
- The lead guest has visited before (e=true), but this does not override condition `a`.

Current observations and environment feedback always override this skill.