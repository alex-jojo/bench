# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions, evaluating sequential conditions (a, b, c) and using the default if all are false.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00), b (train arrival), c (three consecutive nights).
2. Map the first true condition to the corresponding hotel.
3. If all conditions are false, use the default logic involving d (arrival after 22:00), e (first visit), and f (group size ≥ 2).

## Retrieved Lessons
- **Condition a (meeting before 09:00):** Selects **Songting Hotel** (HT-ht09-h11) or **Yunbo Hotel** (HT-ht09-h07). Prioritize **Songting Hotel** for explicit mapping.
- **Condition b (train arrival):** Selects **Qinglan Hotel** (ht-ht09-h01).
- **Condition c (three consecutive nights):** Selects **Yunbo Hotel** (ht-ht09-h19).
- **Default (d and f true):** Selects **Songting Hotel** (HT-ht09-h05).

## Execution Checklist
1. **Check condition a:** Meeting starts at 08:59 → **True**. Select **Songting Hotel**.
2. **If a is false:** Check condition b (train arrival → **True**). Select **Qinglan Hotel**.
3. **If b is false:** Check condition c (3 nights → **True**). Select **Yunbo Hotel**.
4. **If all false:** Check d (arrival at 21:59 → **False**) and f (group size ≥ 2 → **True**). Default to **Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order: a → b → c.
- Verify arrival time cutoffs (22:00) and group size (≥ 2) accurately.
- Resolve conflicts by prioritizing explicit mappings (e.g., Songting for a).
Current observations and environment feedback always override this skill.