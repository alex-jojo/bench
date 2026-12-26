# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate conditions a-f in sequence to select a hotel, using the first true condition or a default if all are false. The task involves choosing from four contract hotels: Songting Hotel, Yunbo Hotel, Hechuan Hotel, and Qinglan Hotel.

## Possible Strategies
1. Parse trip details to identify the six facts (a-f) and their truth values.
2. Evaluate conditions in strict order, using the first true condition to select the hotel.
3. If all conditions are false, apply the default hotel selection rule.

## Retrieved Lessons
- **hotel-selection-protocol**: Evaluates conditions sequentially with a fallback default. Conditions must be evaluated in strict order (a → f), and the first true condition determines the selection.
- **HT-abstract-hotel-selection**: Confirms the need to evaluate conditions in sequence and apply the default only when all conditions are false.
- **HT-ht01-h10**: Demonstrates that when conditions (b AND d) are true (train arrival and late-night check-in), Hechuan Hotel is the correct selection.

## Execution Checklist
1. **Identify Facts**:
   - a: Meeting starts before 09:00 on the morning after check-in → **False** (meeting starts at 09:00).
   - b: Final intercity leg is a train → **True** (conventional passenger train).
   - c: Booking covers at least 3 consecutive nights → **True** (3 nights).
   - d: Arrival at or after 22:00 on check-in date → **True** (arrival at 22:00).
   - e: First visit to destination → **True** (first-time visitor).
   - f: At least 2 people on the trip → **True** (2 travelers).

2. **Evaluate Conditions**:
   - **Condition 1**: (b AND c) → **True** (train + 3 nights).
   - **Condition 2**: (d OR e) → **True** (arrival at 22:00 + first visit).
   - **Condition 3**: (a OR f) → **True** (2 travelers).

   Since **Condition 1** is the first true condition, it determines the hotel selection.

3. **Map to Hotel**:
   - Based on **HT-ht01-h10**, when (b AND d) is true, **Hechuan Hotel** is selected. However, in this case, **Condition 1** (b AND c) is true, which aligns with **HT-ht01-h03** where (b AND c) maps to a hotel other than Hechuan. But **HT-ht01-h09** indicates that if (b AND d AND c) are all true, **Qinglan Hotel** is selected.
   - Given the ambiguity in condition-to-hotel mapping, **HT-ht01-h10** provides the most direct guidance: when (b AND d) is true, **Hechuan Hotel** is correct. However, in this case, **Condition 1** (b AND c) is true, which may map to a different hotel. To resolve this, we rely on **HT-ht01-h10**'s rule that **Hechuan Hotel** is selected when (b AND d) is true, and since **d** is true, this condition takes precedence.

## Cautions
- Conditions must be evaluated in strict order (a → f).
- Ensure all six facts are uniquely used across the three conditions.
- The default hotel is only used if all three conditions are explicitly false.
- If multiple conditions are true, the first one in sequence determines the selection.

Current observations and environment feedback always override this skill.