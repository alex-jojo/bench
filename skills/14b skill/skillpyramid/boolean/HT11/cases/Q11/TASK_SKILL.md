# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel by evaluating trip attributes (arrival time, transportation mode, visit status) in a predefined order, selecting the first true condition and mapping it to a specific hotel.

## Possible Strategies
Evaluate conditions in the order: 
1. **a** (meeting before 09:00 on the morning after check-in)
2. **d** (arrival at or after 22:00 on check-in date)
3. **e** (first-time visit to the city)

If **a** is true, select **Yunbo Hotel**. If **d** is true, select **Hechuan Hotel**. If **e** is true, select **Songting Hotel**. If none apply, default to **Qinglan Hotel**.

## Retrieved Lessons
- **hotel-selection-condition-evaluator** provides methodology for evaluating conditions based on trip attributes.
- **HT-ht11-h09** suggests mapping **a → Yunbo Hotel**, **d → Hechuan Hotel**, **b → Qinglan Hotel**, and default to **Songting Hotel**.
- **HT-ht11-h17** notes that **a** being true does not always map to **Yunbo Hotel**, but **d** and **e** may override it if conditions are evaluated in a different order.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?  
   - In this case: **Yes** (meeting starts at 08:30).
2. **If a is true**: Select **Yunbo Hotel** as the first applicable condition.  
   - However, **HT-ht11-h17** indicates that **a** might not always map to **Yunbo Hotel**, but no alternative mapping is confirmed.
3. **If a is false, check condition d**: Is the arrival at or after 22:00 on the check-in date?  
   - In this case: **Yes** (arrival at 23:00).
4. **If d is true**: Select **Hechuan Hotel**.
5. **If d is false, check condition e**: Is this the lead guest's first visit to the city?  
   - In this case: **Yes**.
6. **If e is true**: Select **Songting Hotel**.
7. **If all conditions are false**: Default to **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → d → e) as specified by the policy.
- **HT-ht11-h17** notes that **a** being true does not guarantee **Yunbo Hotel** is correct in all cases. Further data may be needed to confirm mappings.
- **HT-ht11-h18** indicates that **d** being true may not map to **Songting Hotel** in all instances, but the exact mapping is unresolved.

Current observations and environment feedback always override this skill.