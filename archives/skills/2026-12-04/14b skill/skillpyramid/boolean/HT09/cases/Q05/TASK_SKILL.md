# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on ordered conditions derived from the lead guest's travel details, meeting times, and booking parameters.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. When a condition is true, select the corresponding hotel. If all are false, use the default. Prioritize condition a (early meeting) over others if true.

## Retrieved Lessons
- HT-ht09-h07: Select Yunbo Hotel when condition **a** (early meeting) is true.
- HT-ht09-h08: Select Hechuan Hotel when conditions **c** (3-night booking) and **f** (2+ travelers) are true.
- HT-ht09-h09: Select Hechuan Hotel when conditions **b** (train arrival) and **d** (arrival after 22:00) are true.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - *In this case: True (08:59).*
2. If **a is true**, select **Yunbo Hotel** per HT-ht09-h07.  
   - *Yunbo Hotel is the correct selection.*
3. If **a is false**, check condition **b** (train arrival).  
   - *In this case: True (conventional train).*
4. If **b is true**, check condition **d** (arrival after 22:00).  
   - *In this case: False (21:59).*
5. If **b and d are true**, select **Hechuan Hotel** per HT-ht09-h09.  
   - *Not applicable here.*
6. If **a, b, and d are false**, check condition **c** (3-night booking) and **f** (2+ travelers).  
   - *In this case: True (3 nights, 2 travelers).*
7. If **c and f are true**, select **Hechuan Hotel** per HT-ht09-h08.  
   - *Not applicable here due to condition a being true.*

## Cautions
- Ensure condition **a** is evaluated first, as it takes precedence over others.
- Verify that all conditions are evaluated in the correct order (a → b → c → d → e → f).
- Do not assume facts not explicitly stated in the trip details (e.g., condition e is false here).

Current observations and environment feedback always override this skill.