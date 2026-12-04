# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip itinerary based on condition-to-hotel mappings, using structured evaluation logic.

## Possible Strategies
Evaluate three ordered conditions derived from trip facts (a-f) using logical expressions. Each condition maps to a specific hotel, with the default as the fallback. Conditions are prioritized in sequence.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: Maps d=true (arrival at or after 22:00) to Yunbo Hotel.
- **HT-ht10-h07**: Maps (c=true AND e=true) (3 consecutive nights and first visit) to Qinglan Hotel.
- **HT-ht10-h02**: Maps a=true (meeting before 09:00) to Songting Hotel.
- **HT-ht10-h12**: Maps b=true (train arrival) to Yunbo Hotel.

## Execution Checklist
1. **Parse trip facts**:
   - a = Meeting starts before 09:00 (true in this case)
   - b = Final intercity leg is by train (false; intercity coach used)
   - c = Booking covers 3+ consecutive nights (true)
   - d = Arrival at or after 22:00 (true)
   - e = First visit to destination (true)
   - f = At least 2 people (true)

2. **Evaluate conditions in order**:
   - **Condition 1**: a (meeting before 09:00) → true → select **Songting Hotel**
   - **Condition 2**: (c AND e) (3+ nights and first visit) → true → select **Qinglan Hotel**
   - **Condition 3**: d (arrival after 22:00) → true → select **Yunbo Hotel**

3. **Select the first true condition**:
   - Since **a** is true and evaluated first, **Songting Hotel** is selected.

4. **Default fallback**:
   - If all conditions are false, select **Hechuan Hotel** (default).

## Cautions
- Ensure conditions are evaluated in the correct priority order (a → b → c → d → e → f).
- Verify that each fact is used exactly once across conditions.
- Default hotel selection should only occur when all conditions are false.

Current observations and environment feedback always override this skill.