# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy conditions and historical feedback.

## Possible Strategies
1. Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in order.
2. Use the first true condition to select the hotel, prioritizing historical feedback.
3. Eliminate invalid options based on conflicting historical data.

## Retrieved Lessons
- When **a = true** (meeting before 09:00), historical feedback indicates **Songting Hotel** is correct (HT-ht07-h05), though **Qinglan Hotel** was invalidated (HT-ht07-h18).
- **b = false** (intercity coach) excludes train-related hotels (HT-ht07-h06, HT-ht07-h14).
- **c = true** (three nights) conflicts with **e = false** (non-first visit), but this scenario does not apply here.
- **d = false** (arrival before 22:00) is irrelevant as **a** takes precedence.

## Execution Checklist
- Confirm **a = true** (meeting at 08:59) is the first true condition.
- Rule out **b = false** (coach arrival) and **c = true** (three nights) as secondary conditions.
- Select **Songting Hotel** based on historical mapping for **a = true** (HT-ht07-h05).
- Verify no conflicting feedback overrides this selection.

## Cautions
- Conflicting historical data for **a = true** (e.g., HT-ht07-h18 invalidates Qinglan Hotel) requires prioritizing the first valid mapping.
- Ensure **a** takes precedence over **d** (arrival time) when both are true.
- Avoid selecting **Hechuan Hotel** (linked to **b = true**) or **Yunbo Hotel** (invalidated for **c = true**).

Current observations and environment feedback always override this skill.