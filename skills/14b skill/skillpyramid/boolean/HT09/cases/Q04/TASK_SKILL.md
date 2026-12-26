# Hotel Selection for Business Trip

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the company's travel policy, using a structured evaluation of conditions derived from the trip itinerary.

## Possible Strategies
Evaluate conditions in the order [a, e AND d, b, c, default], using boolean logic to determine the first true condition. Map the first true condition to the corresponding hotel using rules derived from retrieved skills.

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel-selection** provides the core logic for sequential condition evaluation.
- **HT-ht09-h20** maps condition d (arrival after 22:00) to Hechuan Hotel.
- **HT-ht09-h12** combines conditions b (train arrival) and e (first visit) to select Yunbo Hotel.
- **HT-ht09-h04** excludes Qinglan Hotel when e AND d is true.
- **HT-ht09-h10** links condition a (early meeting) to Songting Hotel and condition e AND d to Yunbo Hotel.
- **HT-ht09-h01** maps conditions a → Hechuan, e AND d → Qinglan, b → Yunbo, and default → Songting.

## Execution Checklist
1. **Check condition a** (meeting starts before 09:00 on the morning after check-in date):  
   - Meeting starts at 09:30 → **a = false**.
2. **Check condition e AND d** (first visit + arrival after 22:00):  
   - e = true (first visit), d = false (arrival at 19:30) → **e AND d = false**.
3. **Check condition b** (final intercity leg is a train):  
   - Final leg is a flight → **b = false**.
4. **Check condition c** (≥3 consecutive nights):  
   - Stay is for 3 nights → **c = true**.
5. **Map first true condition to hotel**:  
   - Since **c = true** is the first true condition, map to the corresponding hotel.  
   - Based on **HT-ht09-h01**, **c** maps to **Qinglan Hotel**.

## Cautions
- Conditions must be evaluated strictly in the order [a, e AND d, b, c, default].
- Hotel mappings depend on retrieved skills and may vary between instances.
- If **c** is true but no explicit mapping exists, default to **Songting Hotel** as per **HT-ht09-h01**.
- Ensure the lead guest's travel details (e.g., arrival time, meeting time) are accurately parsed from the trip description.

Current observations and environment feedback always override this skill.