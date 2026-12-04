# Hotel Selection Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) by evaluating conditions in a strict order (a → b → c → d → e → f) and applying the first true condition, with a default fallback.

## Possible Strategies
Evaluate conditions in sequence: a (early meeting) → b (train travel) → c (three+ nights) → d (late arrival) → e (first visit) → f (group size ≥2). Select the hotel mapped to the first true condition, or the default if all are false.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: Conditions must be evaluated in strict order (a → b → c → d → e → f), with the first true condition determining the hotel.
- **HT-ht03-h02**: When b (train) and d (arrival ≥22:00) are true, the hotel is **Yunbo Hotel**.
- **HT-ht03-h06**: When a (early meeting) is true, the hotel is **not Hechuan Hotel** (suggesting alternative mapping).

## Execution Checklist
1. **Parse trip details**:
   - Check-in date, arrival time, meeting time, travel mode, visit status, group size.
2. **Evaluate conditions in order**:
   - **Condition a**: Meeting starts strictly before 09:00 on the morning after check-in (true for 08:45).
   - **Condition b**: Final intercity leg is a train (false: flight + metro).
   - **Condition c**: Booking covers ≥3 consecutive nights (true: 4 nights).
   - **Condition d**: Arrival ≥22:00 on check-in date (true: 00:20 next day).
   - **Condition e**: First visit to city (true).
   - **Condition f**: ≥2 travelers (false: only lead guest).
3. **Select hotel**:
   - **Condition a** is true (first in sequence), so select the hotel mapped to **a**.
   - Based on **HT-ht03-h06**, **Hechuan Hotel** is incorrect for **a**.
   - Based on **HT-ht03-h02**, **Yunbo Hotel** is associated with **b** and **d**.
   - Since **a** is true and **Hechuan** is invalid, the correct hotel for **a** is likely **Songting Hotel** or **Qinglan Hotel**.
   - Default is **Hechuan Hotel** (used when all conditions are false).

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).
- Hotel mappings for conditions are not explicitly defined in this task; rely on historical feedback (e.g., **HT-ht03-h06** invalidates Hechuan for **a**).
- If **a** is true, avoid selecting **Hechuan Hotel** based on **HT-ht03-h06**.

Current observations and environment feedback always override this skill.