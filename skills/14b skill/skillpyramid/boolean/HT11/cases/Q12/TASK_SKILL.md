# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel by evaluating six trip attributes (a-f) in a predefined order, selecting the first true condition and mapping it to a specific hotel using lower-level skills.

## Possible Strategies
1. Check condition **a**: Meeting starts strictly before 09:00 on the morning after check-in.
2. If **a** is false, check condition **d**: Arrival at or after 22:00 on check-in date.
3. If **a** and **d** are false, check condition **e**: Lead guest's first visit to destination city.
4. If all three are false, apply the default hotel selection rule.

## Retrieved Lessons
- **HT-ht11-h09**: If **a** is true, select **Yunbo Hotel**. If **d** is true, select **Hechuan Hotel**. If **b** is true, select **Qinglan Hotel**. Default to **Songting Hotel**.
- **HT-ht11-h17**: When **a** is true, **Yunbo Hotel** is incorrect, suggesting **a** maps to a different hotel.
- **HT-ht11-h02**: When **d** is true and **e** is true, prioritize **d** over **e** for hotel selection.

## Execution Checklist
1. **Check condition a**:
   - Meeting starts before 09:00 on the morning after check-in.
   - *In this case, the meeting starts at 09:30 → a = false.*
2. **Check condition d**:
   - Arrival at or after 22:00 on check-in date.
   - *Arrival is at 19:30 → d = false.*
3. **Check condition e**:
   - Lead guest's first visit to the city.
   - *This is true → e = true.*
4. **Select hotel based on the first true condition**:
   - Since **e** is the first true condition, apply the rule for **e**.
   - *Based on HT-ht11-h02, when **d** is false and **e** is true, the hotel is determined by **e**.*
   - *However, no explicit mapping for **e** is provided. Default to **Songting Hotel** if all conditions are false, but since **e** is true, this may override the default.*

## Cautions
- Ensure condition evaluation order is strictly followed: **a → d → e**.
- Arrival time comparisons must use local time.
- If **e** is true but no explicit hotel mapping exists, default to **Songting Hotel**.
- The exact mapping of **e** to a hotel is ambiguous; use **Songting Hotel** as a fallback if no other condition applies.

Current observations and environment feedback always override this skill.