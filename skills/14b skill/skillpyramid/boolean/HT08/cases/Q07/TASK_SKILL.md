# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on the company's travel policy, which evaluates conditions related to arrival time, transport mode, meeting schedules, and trip details.

## Possible Strategies
Evaluate three ordered conditions derived from trip facts (arrival time, transport mode, visit status, etc.) using the company's policy rules. Use the first true condition to select a hotel; if all are false, use the default.

## Retrieved Lessons
- **HT-ht08-h13**: Select Hechuan Hotel if the lead guest's final intercity leg is a train (condition b = true) and condition a (meeting before 09:00) is false.
- **HT-ht08-h16**: Select Qinglan Hotel if arrival is by train (b = true) after 22:00 (d = true) and meeting is before 09:00 (a = true).
- **HT-ht08-h10**: Select Hechuan Hotel if the booking covers three consecutive nights (c = true) and arrival is at or after 22:00 (d = true).

## Execution Checklist
1. **Parse trip facts**:
   - Check arrival time (20:40 on check-in date) → d = false (before 22:00).
   - Confirm transport mode (high-speed train) → b = true.
   - Verify meeting time (14:00 next day) → a = false (after 09:00).
   - Confirm first-time visit (e = true) and number of travelers (f = true).

2. **Evaluate conditions in order**:
   - **Condition 1**: If a = true (meeting before 09:00), apply hotel rule for condition a (not applicable here).
   - **Condition 2**: If b = true (train arrival) and d = true (arrival ≥22:00), select Qinglan Hotel (not applicable here, as d = false).
   - **Condition 3**: If b = true (train arrival) and a = false, select Hechuan Hotel (applies here).

3. **Default selection**:
   - If none of the conditions are met, default to Hechuan Hotel (not needed here, as Condition 3 applies).

## Cautions
- Strictly follow condition evaluation order: a → b/d → e/f.
- Arrival time cutoffs (22:00) and meeting time cutoffs (09:00) are critical.
- Train vs. non-train transport distinction is essential (b = true only for trains).
- The default hotel (Hechuan Hotel) is used only when all conditions are false.

Current observations and environment feedback always override this skill.