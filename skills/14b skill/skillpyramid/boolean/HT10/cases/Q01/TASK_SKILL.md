# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the company's travel policy conditions (a-f) and the trip itinerary.

## Possible Strategies
Evaluate three ordered conditions derived from trip facts (a-f) using logical operators. The first true condition determines the hotel; otherwise, use the default. Conditions are built from the six facts with each fact used exactly once across the three conditions.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: If arrival is after 22:00 on check-in date (d = true), select Yunbo Hotel.
- **HT-ht10-h07**: If booking covers 3+ consecutive nights (c = true) **and** it's the lead guest's first visit (e = true), select Qinglan Hotel.
- **HT-ht10-h08**: If the first meeting starts before 09:00 (a = true), select Qinglan Hotel.

## Execution Checklist
1. **Parse Trip Facts**:
   - a: Meeting starts strictly before 09:00 on the morning after check-in (false: 09:30).
   - b: Final intercity leg is a train (false: flight + taxi).
   - c: 3+ consecutive nights (true).
   - d: Arrival at or after 22:00 on check-in date (false: 19:30).
   - e: First visit to the city (true).
   - f: At least two people on trip (false: only lead guest).

2. **Construct Ordered Conditions**:
   - **Condition 1**: a (false).
   - **Condition 2**: c AND e (true: 3 nights + first visit).
   - **Condition 3**: d (false).

3. **Map First True Condition**:
   - Condition 2 (c AND e) maps to **Qinglan Hotel** (per HT-ht10-h07).

4. **Default Hotel**:
   - Only used if all conditions are false (not applicable here).

## Cautions
- Ensure conditions are evaluated in strict order: a → b → c → d → e → f.
- Verify that each of the six facts is used exactly once across the three conditions.
- Do not assume default hotel (Hechuan Hotel) unless all conditions are explicitly false.

Current observations and environment feedback always override this skill.