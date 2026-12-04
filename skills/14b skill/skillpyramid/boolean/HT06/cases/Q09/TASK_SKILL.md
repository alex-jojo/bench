# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on company policy conditions involving arrival time, travel method, stay duration, and other factors.

## Possible Strategies
Evaluate conditions in order of priority:
1. If the first meeting starts before 09:00 (a = true) and it's the lead guest's first visit (e = true), select Songting Hotel.
2. If the booking has ≥3 consecutive nights (c = true) and arrival is after 22:00 (d = true), select Yunbo Hotel.
3. If the lead guest's final intercity leg is a train (b = true) and there are ≥2 travelers (f = true), select Qinglan Hotel.
4. If none of the above conditions are met, default to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht06-h03**: When a = true (meeting before 09:00), select Songting Hotel.
- **HT-ht06-h11**: When d = true (arrival after 22:00), b = true (train), and c = true (3+ nights), select Yunbo Hotel.
- **HT-ht06-h17**: When b = true (train) and f = true (≥2 travelers), select Qinglan Hotel.
- **HT-ht06-h01**: When a = true, avoid Qinglan Hotel (as it was incorrectly selected in a prior case).

## Execution Checklist
1. Evaluate condition a (meeting starts before 09:00) and e (first visit to city):
   - If both are true, select **Songting Hotel**.
2. If a/e is false, evaluate condition c (≥3 consecutive nights) and d (arrival ≥22:00):
   - If both are true, select **Yunbo Hotel**.
3. If c/d is false, evaluate condition b (train as final leg) and f (≥2 travelers):
   - If both are true, select **Qinglan Hotel**.
4. If none of the above conditions are true, select **Qinglan Hotel** as the default.

## Cautions
- Conditions must be evaluated in strict order (a/e → c/d → b/f).
- Avoid assuming command availability; use only the allowed_values_for_label.
- If a = true, **do not** select Qinglan Hotel (based on HT-ht06-h01 feedback).
- Default to Qinglan Hotel only when all conditions are explicitly false.

Current observations and environment feedback always override this skill.