# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel from four options based on condition-based evaluation logic derived from the company's travel policy.

## Possible Strategies
Evaluate trip facts against three ordered conditions (b → d → f) using structured logic from retrieved skills. Map the first true condition to its corresponding hotel selection.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: If arrival is at or after 22:00 (d = true), select Yunbo Hotel.
- **HT-ht10-h12**: If lead guest arrives by train (b = true), select Yunbo Hotel.
- **HT-ht10-h07**: If conditions c (3+ nights) and e (first visit) are both true, select Qinglan Hotel.

## Execution Checklist
1. Parse trip details to extract:
   - Arrival time (local to destination)
   - Travel method (intercity leg)
   - Party size
   - Lead guest's visit status
   - Meeting schedule
2. Evaluate conditions in strict order:
   - **Condition b**: Is the lead guest's final intercity leg a train (high-speed or conventional)?
     - If true, select **Yunbo Hotel** (HT-ht10-h12).
   - **Condition d**: Is arrival at or after 22:00 on check-in date?
     - If true, select **Yunbo Hotel** (condition-d-to-yunbo-hotel-mapping).
   - **Condition f**: Are at least two people traveling (including lead guest)?
     - If true, default to **Hechuan Hotel** (as no other conditions apply).
3. If all conditions are false, use **Hechuan Hotel** as the default.

## Cautions
- Conditions must be evaluated in the strict order: b → d → f.
- Arrival times are local to the destination; ensure time zones are correctly interpreted.
- Only one condition can be true at a time (per task structure constraints).
- If a condition's mapping conflicts with another, the first true condition in the ordered sequence takes precedence.

Current observations and environment feedback always override this skill.