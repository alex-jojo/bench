# Hotel Selection Based on Business Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on the company's travel policy, which evaluates conditions in priority order (a > d > e > c > b > f).

## Possible Strategies
Evaluate conditions in the specified priority order to identify the first true condition. Map the first true condition to the corresponding hotel using pre-defined rules. If no conditions apply, use the default hotel selection.

## Retrieved Lessons
- **HT-ht01-h09**: Qinglan Hotel is selected when the first true condition is three consecutive nights (c) and the lead guest's travel includes a train (b).
- **ht-ht01-h16**: Yunbo Hotel is selected when the first true condition is train travel (b) and the trip includes at least two people (f).
- **HT-ht01-h18**: Qinglan Hotel is selected when the first true condition is the lead guest's first visit (e) and the travel includes a train (b).
- **HT-ht01-h13**: Qinglan Hotel is selected when the first true condition is arrival ≥22:00 on the check-in date (d).
- **HT-ht01-h10**: Hechuan Hotel is selected when the first true condition is arrival ≥22:00 on the check-in date (d).
- **evaluate-conditions-for-hotel-selection**: Conditions are evaluated in priority order (a > d > e > c > b > f) to identify the first true condition.

## Execution Checklist
1. Parse trip details to extract facts:
   - a: Meeting starts strictly before 09:00 on the morning after check-in.
   - b: Lead guest's final intercity leg is a train.
   - c: Booking covers at least three consecutive nights.
   - d: Arrival time ≥22:00 on check-in date.
   - e: Lead guest's first visit to the destination.
   - f: At least two people on the trip.
2. Evaluate conditions in priority order (a > d > e > c > b > f).
3. Identify the first true condition:
   - If **a** is true (meeting starts before 09:00), use the default hotel (Songting Hotel, as no specific rule exists for a in retrieved skills).
   - If **d** is true (arrival ≥22:00), select **Hechuan Hotel** (based on HT-ht01-h10).
   - If **e** is true (first visit) and **b** is true (train), select **Qinglan Hotel** (based on HT-ht01-h18).
   - If **b** is true (train) and **f** is true (≥2 travelers), select **Yunbo Hotel** (based on ht-ht01-h16).
   - If **c** is true (three consecutive nights) and **b** is true (train), select **Qinglan Hotel** (based on HT-ht01-h09).
4. If no conditions apply, use the default hotel (Songting Hotel).

## Cautions
- Condition mappings may vary between instances; ensure the first true condition is correctly identified.
- The default hotel (Songting Hotel) is used if no conditions apply or if a condition lacks a specific rule.
- Transportation mode classification (train vs. other) is critical for condition **b**.
- The priority order (a > d > e > c > b > f) must be strictly followed to avoid errors.

Current observations and environment feedback always override this skill.