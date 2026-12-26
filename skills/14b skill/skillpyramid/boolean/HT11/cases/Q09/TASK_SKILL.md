# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on six trip attributes (a-f) and predefined condition evaluation rules.

## Possible Strategies
Evaluate three ordered conditions using trip facts (a-f) to determine the hotel. Conditions are constructed from the six facts, each used exactly once. Use the first true condition; if none, use the default.

## Retrieved Lessons
- **hotel-selection-condition-evaluator** provides the framework for evaluating conditions based on trip attributes.
- **HT-ht11-h13** indicates that when a and c are true, Yunbo Hotel is incorrect.
- **HT-ht11-h09** suggests that if a is true, Yunbo Hotel is selected, but this may conflict with other conditions.

## Execution Checklist
1. **Parse trip details** to identify relevant facts:
   - a: Meeting starts before 09:00 on the morning after check-in (true).
   - b: Lead guest's final intercity leg is a train (true).
   - c: Booking covers at least three consecutive nights (true).
   - d: Arrival at or after 22:00 on check-in date (false).
   - e: Lead guest's first visit to the city (false).
   - f: At least two people on the trip (false).

2. **Construct three conditions** using the six facts, ensuring each fact is used exactly once. Based on the retrieved skills, possible conditions could be:
   - Condition 1: a (true)
   - Condition 2: (b AND c) (true)
   - Condition 3: d (false)

3. **Evaluate conditions in order**:
   - Condition 1 (a) is true, so it determines the hotel.

4. **Select the hotel** corresponding to the first true condition. However, HT-ht11-h13 indicates that when a and c are both true, Yunbo Hotel is incorrect. This suggests the correct hotel might be Hechuan Hotel instead, as inferred from other conditions.

## Cautions
- Conditions must be explicitly constructed from the six facts, ensuring each fact is used exactly once.
- Default hotel selection requires all conditions to be false.
- Time comparisons must use local destination time.
- Conflicting mappings from retrieved skills (e.g., HT-ht11-h09 vs. HT-ht11-h13) may require further clarification.

Current observations and environment feedback always override this skill.