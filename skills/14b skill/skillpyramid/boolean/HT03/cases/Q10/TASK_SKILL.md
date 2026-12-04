# Hotel Policy Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate hotel selection conditions (a → b → c → d → e → f) in strict order to select the appropriate contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on a business trip itinerary.

## Possible Strategies
Evaluate conditions sequentially, applying the first true condition. Use retrieved lessons to infer hotel mappings from historical feedback when explicit mappings are not provided.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: Conditions must be evaluated in strict order (a → b → c → d → e → f). The first true condition determines the hotel.
- **HT-ht03-h06**: When **a** (early meeting) is true, **Hechuan Hotel** is incorrect. This implies **a** likely maps to **Songting** or **Yunbo**.
- **HT-ht03-h15**: When **a** (early meeting) and **e** (first visit) are both true, **Yunbo Hotel** is incorrect. This suggests **a** might map to **Songting**.
- **HT-ht03-h05**: When **a** is true, **Qinglan Hotel** is incorrect. This further supports **a** mapping to **Songting**.

## Execution Checklist
1. **Evaluate Condition a**: 
   - Check if the first meeting after check-in starts strictly before 09:00.
   - In this case, the meeting starts at 08:59 → **a is true**.
   - Based on historical feedback, **a** maps to **Songting Hotel** (since **Hechuan**, **Yunbo**, and **Qinglan** were ruled out in similar cases).

2. **If a is false**, evaluate **Condition b**:
   - Check if the lead guest’s final intercity leg is a train (high-speed or conventional).
   - In this case, **b is true** (conventional train), but **a** was already true, so **b** is not evaluated.

3. **If b is false**, evaluate **Condition c**:
   - Check if the booking includes at least three consecutive nights.
   - In this case, **c is true** (3 nights), but **a** was already true, so **c** is not evaluated.

4. **If all conditions are false**, apply the default hotel.
   - Not applicable here since **a** is true.

## Cautions
- Hotel mappings for conditions are inferred from historical feedback (e.g., **a** likely maps to **Songting**).
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).
- Default hotel is only used when all conditions are false.
- Historical feedback may not fully resolve all hotel-to-condition mappings.

Current observations and environment feedback always override this skill.