# Hotel Selection Based on Condition Evaluation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy by evaluating conditions a, c, and d in priority order, then applying the default if all are false.

## Possible Strategies
1. Evaluate conditions in the order: **a (meeting before 09:00)** → **c (3 consecutive nights)** → **d (arrival at or after 22:00)**.
2. Map the first true condition to the corresponding hotel:
   - **a = true** → Hechuan Hotel (condition-a-hechuan-hotel)
   - **c = true** → Qinglan Hotel (HT-ht03-h07)
   - **d = true** → Yunbo Hotel (HT-ht03-h11)
3. If all conditions are false, use the default logic (e.g., Songting Hotel for first-time visitors via train).

## Retrieved Lessons
- **Condition-a-hechuan-hotel**: Prioritize a (meeting before 09:00) for Hechuan Hotel.
- **HT-ht03-h11**: Use d (arrival at 22:00+) for Yunbo Hotel if a and c are false.
- **HT-ht03-h10**: Songting Hotel is a fallback for e (first visit) and b (train arrival), but only if a, c, d are false.

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:30 (before 09:00) → **true**.
2. **Check condition c**: 3 consecutive nights → **true**.
3. **Check condition d**: Arrival at 23:00 (after 22:00) → **true**.
4. **Evaluate priority**: a is the first true condition.
5. **Select hotel**: Hechuan Hotel (condition-a-hechuan-hotel).

## Cautions
- **Condition a takes priority** over e and b, even if e and b are true.
- **Do not override** the evaluation order (a → c → d).
- **Default logic** applies only if all three conditions (a, c, d) are false.
- **Verify arrival time** against 22:00 cutoff for d.

Current observations and environment feedback always override this skill.