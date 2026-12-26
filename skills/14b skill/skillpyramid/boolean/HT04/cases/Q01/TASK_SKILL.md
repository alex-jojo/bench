# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel from four options based on the company's travel policy, which evaluates three ordered conditions (a, b, c) and defaults to a fourth option if all conditions are false.

## Possible Strategies
Evaluate the three ordered conditions (a, b, c) using the trip details:
1. **Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
2. **Condition b**: Final intercity leg is a train (high-speed or conventional).
3. **Condition c**: Booking covers at least three consecutive nights.

If **any condition is true**, select the corresponding hotel. If **all are false**, apply the default.

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Conditions must be evaluated in strict sequence (a → b → c). The first true condition determines the hotel.
- **HT-ht04-h05**: When **b** (train arrival) is true, **Hechuan Hotel** is incorrect. The correct hotel for **b** may be **Qinglan Hotel**.
- **HT-ht04-h12**: When **all conditions are false**, the default hotel is applied. Incorrect submission of **Hechuan Hotel** implies the default is not Hechuan.
- **HT-ht04-h14**: When **b** is true, **Hechuan Hotel** is explicitly ruled out.

## Execution Checklist
1. **Parse trip details**:
   - Check-in date and arrival time (20:40 on check-in date).
   - Meeting time (14:00 the next day).
   - Travel method (high-speed train).
   - Group size (3 people).
   - Lead guest's visit history (visited before).
   - Stay duration (1 night).

2. **Evaluate conditions**:
   - **Condition a**: Meeting starts before 09:00?  
     → **False** (meeting at 14:00).
   - **Condition b**: Final intercity leg is a train?  
     → **True** (high-speed train).
   - **Condition c**: Booking covers ≥3 nights?  
     → **False** (1 night).

3. **Select hotel**:
   - Since **b** is true, apply the hotel mapped to **b** (train arrival).  
     → **Qinglan Hotel** (per HT-ht04-h05).

4. **Default fallback**:
   - If all conditions were false, apply the default hotel (not Hechuan, per HT-ht04-h12).

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c).
- **Condition b** (train arrival) explicitly rules out **Hechuan Hotel** (HT-ht04-h14).
- The **default hotel** is not Hechuan (per HT-ht04-h12), but the exact mapping is unresolved.
- Avoid assuming **Hechuan Hotel** is the default unless explicitly confirmed.

Current observations and environment feedback always override this skill.