# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) by evaluating conditions in a strict order (a → b → c → d → e → f), applying the first true condition, or using the default if all are false.

## Possible Strategies
Evaluate conditions in sequence:
1. **Condition a**: Check if the first meeting after check-in starts strictly before 09:00.
2. **Condition b**: Check if the lead guest's final intercity leg is a train (high-speed or conventional).
3. **Condition c**: Check if the booking includes at least three consecutive nights.
4. **Condition d**: Check if arrival is at or after 22:00 on the check-in date.
5. **Condition e**: Check if this is the lead guest’s first visit to the destination.
6. **Condition f**: Check if at least two people are on the trip (including the lead guest).

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema** (provides procedural schema): Conditions must be evaluated in strict order (a → b → c → d → e → f). The first true condition determines the hotel.
- **hotel-selection-ordered-condition-evaluation** (defines sequential evaluation): Default is used only if all conditions are false.
- **hotel-selection-condition-order** (emphasizes order): Specific hotel mappings for each condition are defined in lower-level skills.
- **HT-ht03-h05**: When **Condition a** is true, **Qinglan Hotel** is incorrect.
- **HT-ht03-h06**: When **Condition a** is true, **Hechuan Hotel** is incorrect.

## Execution Checklist
1. **Parse Trip Details**:
   - Check-in date and arrival time.
   - Meeting schedule (start time after check-in).
   - Travel mode for the lead guest’s final intercity leg.
   - Visit status (first-time visitor or not).
   - Number of travelers (group size).
   - Duration of stay (consecutive nights).

2. **Evaluate Conditions in Order**:
   - **Condition a**: Meeting starts strictly before 09:00 on the morning after check-in. If true, select the associated hotel.
   - **Condition b**: Lead guest’s final intercity leg is a train (high-speed or conventional). If true, select the associated hotel.
   - **Condition c**: Booking includes at least three consecutive nights. If true, select the associated hotel.
   - **Condition d**: Arrival is at or after 22:00 on the check-in date. If true, select the associated hotel.
   - **Condition e**: Lead guest’s first visit to the destination. If true, select the associated hotel.
   - **Condition f**: At least two people on the trip (including the lead guest). If true, select the associated hotel.

3. **Apply Default if All Conditions Are False**:
   - Use the default hotel if all conditions are false.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). Reordering may lead to incorrect selections.
- Specific hotel mappings for each condition are defined in lower-level skills (e.g., HT-ht03-h01, HT-ht03-h02).
- **Condition a** maps to a hotel other than **Qinglan Hotel** or **Hechuan Hotel** (based on HT-ht03-h05 and HT-ht03-h06).
- Ensure that all six facts (a-f) are used exactly once across the three conditions in the instance.

Current observations and environment feedback always override this skill.