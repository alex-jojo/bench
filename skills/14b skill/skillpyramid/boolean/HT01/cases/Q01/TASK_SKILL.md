# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options (Songting, Yunbo, Hechuan, Qinglan) by evaluating six conditions (a-f) in sequence, with the first true condition determining the choice. If all conditions are false, use the default hotel.

## Possible Strategies
Evaluate conditions in strict order (a-f) using the following mappings inferred from historical data:
1. **Condition 1**: a (early meeting) AND e (first visit) → **Yunbo Hotel** (based on HT-ht01-h07, where incorrect selection of Hechuan Hotel implies a different mapping).
2. **Condition 2**: b (train arrival) AND d (late arrival) → **Hechuan Hotel** (confirmed in HT-ht01-h10).
3. **Condition 3**: c (3+ nights) AND f (group travel) → **Qinglan Hotel** (implied by HT-ht01-h09).
4. **Default**: **Songting Hotel** (assumed as the fallback when all conditions fail).

## Retrieved Lessons
- From **hotel-selection-protocol** and **HT-abstract-hotel-selection**, conditions a-f must be evaluated in sequence, with the first true condition dictating the hotel choice.
- From **HT-ht01-h07**, when a (early meeting) and e (first visit) are true, the hotel is **not Hechuan Hotel** (as previously submitted incorrectly).
- From **HT-ht01-h10**, when b (train) and d (late arrival) are true, the correct hotel is **Hechuan Hotel**.
- From **HT-ht01-h09**, when b (train), d (late arrival), and c (3+ nights) are true, the hotel is **Qinglan Hotel**.

## Execution Checklist
1. **Parse Trip Details**:
   - a = Meeting starts before 09:00 on the day after check-in (true: 08:30).
   - b = Final intercity leg is a train (true: high-speed train).
   - c = 3+ consecutive nights (true: 3 nights).
   - d = Arrival ≥22:00 on check-in date (true: 23:00).
   - e = First visit to destination (true).
   - f = ≥2 travelers (true: 2 people).

2. **Evaluate Conditions in Order**:
   - **Condition 1**: a AND e → **true** (both true). Map to **Yunbo Hotel**.
   - **Condition 2**: b AND d → **true**, but **Condition 1 takes precedence**.
   - **Condition 3**: c AND f → **true**, but **Condition 1 takes precedence**.

3. **Select Hotel**:
   - **Yunbo Hotel** is selected based on Condition 1 (a AND e).

## Cautions
- **Condition-to-Hotel Mapping**: The exact mapping between conditions and hotels is inferred from historical data and may not be explicitly stated in the task definition.
- **Order Sensitivity**: Earlier conditions override later ones, even if subsequent conditions are also true.
- **Default Hotel**: If all conditions are false, **Songting Hotel** is the fallback, but this case does not reach that stage.

Current observations and environment feedback always override this skill.