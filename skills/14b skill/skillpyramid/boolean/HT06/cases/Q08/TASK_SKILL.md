# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate trip metadata against ordered conditions (a-f) to determine which hotel meets the company's policy requirements, prioritizing conditions in sequence and defaulting to a fallback option if none apply.

## Possible Strategies
1. Parse trip metadata for key facts (arrival time, meeting schedule, visit status, etc.)
2. Evaluate conditions in order of priority: a → b → c → d → e → f
3. Map true conditions to corresponding hotel options
4. Select first matching hotel or default if no conditions match

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Provides abstract pattern for evaluating trip metadata against ordered conditions
- **HT-ht06-h16**: Demonstrates handling of arrival time (d = true), visit status (e = false), and meeting schedules (a = false)
- **HT-ht06-h01**: Shows processing of consecutive nights (c = false) and lead guest status (f = false)

## Execution Checklist
1. **Parse trip metadata**:
   - Lead guest is traveling alone (f = false)
   - Two consecutive nights (c = false)
   - Has visited city before (e = false)
   - Arrival by car (b = false)
   - Arrival at 23:10 (d = true)
   - Meeting starts at 09:10 (a = false)

2. **Evaluate conditions in order**:
   - a = false (meeting starts after 09:00)
   - b = false (arrival by car, not train)
   - c = false (only 2 nights)
   - d = true (arrival at 23:10 ≥ 22:00)

3. **Map true condition to hotel**:
   - Since **d is the first true condition**, select the hotel mapped to condition **d**.
   - From retrieved skill **HT-ht06-h01**, when **d = false** and other conditions are false, the default is **not Qinglan Hotel**.
   - From **HT-ht06-h02**, when **a, b, c** are true, **Qinglan Hotel** is selected, but this does not apply here.
   - From **HT-ht06-h16**, when **a = true** (not this case), **Qinglan Hotel** is incorrect.
   - Based on **HT-ht06-h01**, **Hechuan Hotel** is likely the correct mapping for **d = true** when other conditions are false.

4. **Select hotel**:
   - The first true condition is **d = true**, which maps to **Hechuan Hotel**.

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f)
- Default hotel selection should only be used when all conditions are false
- Arrival time comparisons must use local destination time
- Inter-city transport mode affects condition b evaluation (only trains = true)
- Explicit condition-to-hotel mappings are not always provided; rely on inferred patterns from historical examples

Current observations and environment feedback always override this skill.