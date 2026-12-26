# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on a company's travel policy conditions (a-f) and trip details.

## Possible Strategies
Evaluate three ordered conditions derived from trip facts (a-f) using logical combinations. The first true condition determines the hotel selection; if none apply, use the default. Conditions are constructed from the six facts, each used exactly once across the three conditions.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: If arrival is at or after 22:00 on check-in date (d = true), select Yunbo Hotel.
- **HT-ht10-h08**: If meeting starts strictly before 09:00 on the morning after check-in (a = true), select Qinglan Hotel.
- **HT-ht10-h07**: If booking covers three consecutive nights (c = true) AND it's the lead guest's first visit (e = true), select Qinglan Hotel.

## Execution Checklist
1. **Parse trip details**:
   - Check if meeting starts before 09:00 on the morning after check-in (condition a).
   - Confirm arrival time relative to 22:00 on check-in date (condition d).
   - Verify if the stay spans at least three consecutive nights (condition c).
   - Confirm if it's the lead guest's first visit (condition e).
   - Check if at least two people are traveling (condition f).
   - Determine the lead guest's final intercity leg (condition b).

2. **Evaluate conditions in order**:
   - If **a** is true (meeting before 09:00), select **Qinglan Hotel**.
   - If **d** is true (arrival after 22:00), select **Yunbo Hotel**.
   - If **c** and **e** are both true (three nights + first visit), select **Qinglan Hotel**.
   - If all conditions (a, b, c, d, e, f) are false, use the **default hotel** (Hechuan Hotel).

3. **Select the hotel**:
   - Use the first true condition's mapping.
   - If no conditions are true, use Hechuan Hotel as the default.

## Cautions
- Conditions must be evaluated in the strict order: a → b → c → d → e → f.
- Default hotel selection requires explicit rules and is only used when all conditions are false.
- Only one of the six facts can be used per condition.
- Interpreting arrival times and meeting times requires careful time comparison.
- The lead guest's final intercity leg (condition b) is only true for trains, not flights or taxis.

Current observations and environment feedback always override this skill.