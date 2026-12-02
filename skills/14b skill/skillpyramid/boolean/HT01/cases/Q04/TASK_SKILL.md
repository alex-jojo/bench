# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on the company's travel policy, evaluating conditions in a strict priority order (a > d > e > c > b > f).

## Possible Strategies
1. Evaluate conditions in priority order to identify the first true condition.
2. Map the first true condition to its corresponding hotel option using retrieved rules.
3. Apply fallback logic if no conditions are met.

## Retrieved Lessons
- **HT-ht01-h09**: Qinglan Hotel is selected when conditions c (three consecutive nights) and b (train travel) are true.
- **HT-ht01-h13**: Qinglan Hotel is selected when condition d (arrival ≥22:00) is the first true condition.
- **HT-ht01-h10**: Hechuan Hotel is selected when condition d is the first true condition.
- **HT-ht01-h16**: Yunbo Hotel is selected when condition b (train travel) and f (≥2 travelers) are true.
- **evaluate-conditions-for-hotel-selection**: Conditions are evaluated in the order a > d > e > c > b > f.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00.  
   - False (meeting starts at 09:00).
2. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - True (arrival at 22:00).
3. **Map to hotel**:  
   - If d is the first true condition, select **Qinglan Hotel** (per HT-ht01-h13).  
   - Conflicting rules (e.g., HT-ht01-h10) are resolved by strict priority order.

## Cautions
- Conflicting retrieved skills may map the same condition to different hotels; priority order must be strictly followed.
- Ensure the lead guest's intercity leg is correctly identified as a train (b = true).
- The default hotel is only used if all conditions are false, which is not the case here.

Current observations and environment feedback always override this skill.