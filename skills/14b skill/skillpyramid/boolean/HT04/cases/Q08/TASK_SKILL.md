# Hotel Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel from four options based on a company's travel policy, using a structured evaluation of trip facts and conditions.

## Possible Strategies
Evaluate conditions in strict priority order (a → b → c). If any condition is true, select the corresponding hotel. If all conditions are false, apply the default hotel. Use the following mappings based on retrieved skill patterns:
- **Condition a (early meeting):** Yunbo Hotel (from HT-ht04-h15)
- **Condition b (train arrival):** Hechuan Hotel (from HT-ht04-h19)
- **Condition c (3+ nights & late arrival):** Qinglan Hotel (inferred from pattern)
- **Default:** Hechuan Hotel (from HT-ht04-h13)

## Retrieved Lessons
- From **HT-ht04-abstract-condition-eval**: Conditions must be evaluated in strict priority order (a → b → c), and the first true condition determines the hotel.
- From **HT-ht04-h15**: When **a** is true (early meeting), **Yunbo Hotel** is selected, overriding other conditions.
- From **HT-ht04-h19**: When **a** is true and **b** is true (train arrival), **Hechuan Hotel** is selected.
- From **HT-ht04-h13**: When all conditions (a, b, c) are false, **Hechuan Hotel** is the default.

## Execution Checklist
1. **Parse trip details** for key facts:
   - Meeting time (a): Is the first meeting before 09:00 on the morning after check-in?
   - Transport mode (b): Is the final intercity leg a train (including high-speed)?
   - Booking duration (c): Does the booking cover at least three consecutive nights?
   - Arrival time (d): Is arrival at or after 22:00 on the check-in date?
   - Visit status (e): Is this the lead guest's first visit?
   - Party size (f): Are there at least two travelers?

2. **Evaluate conditions in order**:
   - **Condition a**: If the first meeting starts before 09:00, select **Yunbo Hotel**.
   - **Condition b**: If the final intercity leg is a train (and a is false), select **Hechuan Hotel**.
   - **Condition c**: If the booking covers ≥3 nights and arrival is after 22:00 (and a, b are false), select **Qinglan Hotel**.
   - **Default**: If all conditions are false, select **Hechuan Hotel**.

3. **Apply constraints**:
   - Ignore local transfers after arrival when evaluating **b**.
   - Treat **d** as true only if arrival is on the check-in date at or after 22:00.
   - **e** and **f** are auxiliary facts used within conditions but do not directly trigger hotel selection.

## Cautions
- Ensure arrival time is interpreted correctly across midnight boundaries (e.g., 00:20 on the day after check-in is **not** on the check-in date).
- Verify transport mode classification: only trains (including high-speed) satisfy **b**; buses, flights, or cars do not.
- Confirm condition evaluation order (a → b → c) matches company policy.
- If **a** is false but **b** is true, **Hechuan Hotel** is selected even if **d** is false.
- The default hotel (**Hechuan Hotel**) is used only when all conditions (a, b, c) are false.

Current observations and environment feedback always override this skill.