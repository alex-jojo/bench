# Hotel Selection Based on Meeting Timing and Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a (meeting timing), b (intercity transport), c (stay duration), and d (arrival time) in priority order. 

## Possible Strategies
1. **Evaluate conditions in priority order**: Check condition a (meeting before 09:00 next day) first, then b (train arrival), followed by c (multi-night stay), and finally d (arrival time cutoff). 
2. **Map conditions to hotels**: 
   - If condition **a** is true, select **Songting Hotel** (confirmed by feedback ruling out Yunbo Hotel).
   - If condition **b** is true (train arrival), select **Qinglan Hotel**.
   - If condition **c** is true (3+ nights) but no higher-priority conditions apply, use default logic.
   - If condition **d** is true (arrival at or after 22:00 cutoff), prioritize based on other conditions.
3. **Use default if all conditions fail**: Default to Qinglan Hotel if no conditions apply.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Confirmed to select **Songting Hotel** (from `ht-ht01-h10` and `HT-ht01-h05`). Incorrect feedback rules out alternatives like Yunbo Hotel.
- **Condition b (train arrival)**: Selects **Qinglan Hotel** (from `hotel-selection-train-arrival` and `HT-ht01-h13`), but this is irrelevant here since the lead guest arrives via coach.
- **Condition c (3+ nights)**: Relevant but secondary to condition a.
- **Condition d (arrival time)**: False here (21:59 < 22:00 cutoff).

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:59 → **True**. Select **Songting Hotel**.
2. **Verify no higher-priority conditions**: No conditions a–d conflict with this result.
3. **Confirm group size and visit status**: Only lead guest (f = false), and e = false (not first visit). These do not override condition a.
4. **Final selection**: **Songting Hotel** is selected as condition a is the first true condition.

## Cautions
- **Condition priority is strict**: Ensure a > b > c > d order is enforced.
- **Avoid overrides**: Do not apply train-arrival (b) or multi-night (c) logic if condition a is true.
- **Default fallback**: Only use if all conditions (a–d) are false, which is not the case here.

Current observations and environment feedback always override this skill.