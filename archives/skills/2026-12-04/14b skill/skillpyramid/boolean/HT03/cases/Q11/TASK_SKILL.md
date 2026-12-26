# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on a structured evaluation of six conditions (a-f) in a strict order, applying the first true condition or a default if all are false.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f, using the first true condition to select the hotel. Each condition is a combination of the six facts, with each fact used exactly once across the three conditions. If all conditions are false, apply the default hotel.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: Confirms the procedural framework for evaluating conditions in strict order.
- **hotel-selection-ordered-condition-evaluation**: Validates the sequential evaluation of conditions a → b → c → d → e → f.
- **hotel-selection-condition-order**: Emphasizes strict evaluation order and default fallback when all conditions fail.
- **HT-ht03-h06**: Demonstrates that when a is true (early meeting), the hotel associated with a is selected, not Hechuan Hotel.
- **HT-ht03-h15**: Indicates that a and e being true may map to a specific hotel, but feedback invalidates Yunbo Hotel in some cases.

## Execution Checklist
1. **Extract facts from the trip details**:
   - a: Meeting starts before 09:00 on the morning after check-in (true: 08:30).
   - b: Lead guest’s final intercity leg is a train (true: high-speed train).
   - c: Booking covers at least three consecutive nights (false: 1 night).
   - d: Arrival at or after 22:00 on check-in date (true: 23:00).
   - e: Lead guest’s first visit to the city (true).
   - f: At least two travelers (true: 2 people).

2. **Evaluate conditions in order**:
   - **Condition a**: True (meeting at 08:30). Select the hotel associated with a.
   - If a were false, evaluate **Condition b**: True (train). Select the hotel associated with b.
   - If b were false, evaluate **Condition d**: True (arrival at 23:00). Select the hotel associated with d.
   - If all conditions are false, apply the default hotel.

3. **Select the hotel**:
   - Based on the retrieved lessons, when a is true, the hotel is **Yunbo Hotel** (as Hechuan Hotel was incorrect in HT-ht03-h06).

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).
- Verify that each of the six facts is used exactly once across the three conditions.
- Do not assume hotel mappings without explicit feedback; use historical examples to infer associations.
- Arrival and meeting times must be interpreted in local time.
- The default hotel is only applied when all conditions are false.

Current observations and environment feedback always override this skill.