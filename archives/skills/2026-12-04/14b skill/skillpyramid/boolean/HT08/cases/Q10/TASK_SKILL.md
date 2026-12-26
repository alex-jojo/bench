# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on the company's travel policy conditions (a-f) and the trip itinerary.

## Possible Strategies
Evaluate conditions in order: 
1. Check if the first meeting after check-in starts before 09:00 (condition a). 
2. If false, check if this is the lead guest's first visit (condition e) and group size ≥2 (condition f). 
3. If false, check if arrival is at or after 22:00 (condition d). 
4. If all are false, default to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht08-h15**: Songting Hotel is selected if condition a (early meeting) is true.
- **HT-ht08-h02**: Songting Hotel is selected if conditions a (early meeting) and e (first visit) are both true.
- **HT-ht08-h01**: Yunbo Hotel is selected if conditions b (train arrival) and d (late arrival) are both true.

## Execution Checklist
1. **Check condition a** (meeting starts before 09:00):
   - Input: Scheduled check-in date and meeting time.
   - Use [atomic-condition-check] with condition identifier "a".
   - If true, select **Songting Hotel**.

2. **If a is false**, check **conditions e and f** (first visit and group size ≥2):
   - Input: First visit status (e) and group size (f).
   - Use [atomic-condition-check] for "e" and "f".
   - If both are true, select **Songting Hotel**.

3. **If e and f are false**, check **condition d** (arrival at or after 22:00):
   - Input: Arrival date/time and check-in date.
   - Use [atomic-condition-check] with condition identifier "d".
   - If true, select **Yunbo Hotel**.

4. **If all conditions are false**, select the **default hotel**:
   - Use **Qinglan Hotel** as the fallback.

## Cautions
- Ensure arrival time is interpreted in **local destination time**.
- Distinguish **intercity transportation modes** (flight vs. train).
- Verify **group size includes the lead guest**.
- Conditions are evaluated in strict order; do not skip or reorder them.

Current observations and environment feedback always override this skill.