# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on the company's travel policy, using conditions related to arrival time, travel method, stay duration, and guest history.

## Possible Strategies
Evaluate three ordered conditions derived from arrival time (d), travel method (b), stay duration (c), and guest history (e, f). Select the first matching hotel option; use default if all conditions fail.

## Retrieved Lessons
- **HT-ht06-h11**: Arrival time (d) and stay duration (c) determine hotel selection when train travel (b) is involved.
- **HT-ht06-h17**: Travel method (b) and party size (f) influence hotel choice, with Qinglan Hotel as a fallback.
- **HT-ht06-h03**: First-time visit (e) and arrival time (d) are key factors, with Songting Hotel as a fallback if a = true.
- **HT-ht06-h16**: Prioritize condition **d** (arrival after 22:00) over earlier conditions like **a** or **c** if true.

## Execution Checklist
1. **Parse Trip Details**:
   - Confirm arrival time is at 22:00 (d = true).
   - Confirm stay duration is 3 consecutive nights (c = true).
   - Confirm travel method is intercity coach (b = false).
   - Confirm lead guest's first visit (e = true).
   - Confirm party size ≥ 2 (f = true).

2. **Evaluate Conditions in Order**:
   - **Condition 1**: Check if the first meeting starts strictly before 09:00 (a). Here, a = false (meeting at 09:00).
   - **Condition 2**: Check if arrival is after 22:00 (d) AND stay is ≥3 nights (c). Both are true.
   - **Condition 3**: Check if first visit (e) AND party size ≥2 (f). Both are true.

3. **Select Hotel Based on First True Condition**:
   - Since **Condition 2** (d AND c) is true, prioritize this over **Condition 3** (e AND f) as per HT-ht06-h16.
   - No explicit hotel mapping for **d AND c** in retrieved skills, but **d** being true suggests avoiding Qinglan Hotel (as in HT-ht06-h01).

4. **Fallback to Default**:
   - If all conditions are false, use Qinglan Hotel via [reuse skill: default-hotel-selection-when-all-conditions-false].

## Cautions
- Conditions must be evaluated in strict order.
- Default hotel is only used when all three conditions are explicitly false.
- Interpreting "after 22:00" requires precise time comparison (e.g., 22:00 is true, 21:59 is false).
- Avoid Qinglan Hotel if **d** is true (as per HT-ht06-h01).
- Ensure **d** is prioritized over earlier conditions like **a** or **c** when true.

Current observations and environment feedback always override this skill.