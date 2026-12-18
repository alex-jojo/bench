# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the trip itinerary and company policy conditions (a, b, c), prioritizing the first true condition in the order a → b → c. If all are false, use the default option.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. In this case, the meeting is at 08:20, so **a = true**.
2. **Map Condition a to Hotel**: Retrieved skills indicate that when **a = true**, the correct hotel is **not** Songting Hotel (HT-ht07-h04) or Qinglan Hotel (HT-ht07-h18). This narrows options to **Yunbo Hotel** or **Hechuan Hotel**.
3. **Check Conflicting Conditions**: While **b = true** (train arrival) and **c = true** (5 consecutive nights), **a** takes precedence due to evaluation order. However, **Hechuan Hotel** is explicitly linked to **b = true** (HT-ht07-h14), but **a = true** overrides it.
4. **Final Decision**: Based on **a = true** and eliminating Songting and Qinglan, the remaining valid option is **Yunbo Hotel**.

## Retrieved Lessons
- **HT-ht07-h04**: When **a = true**, Songting Hotel is invalid.  
- **HT-ht07-h18**: When **a = true**, Qinglan Hotel is invalid.  
- **HT-ht07-h14**: When **b = true**, Hechuan Hotel is valid, but **a = true** overrides it.  

## Execution Checklist
- **Confirm Condition a**: Meeting at 08:20 → **a = true**.  
- **Rule Out Songting and Qinglan**: Based on feedback for **a = true**.  
- **Check for Conflicts**: Ensure **a** overrides **b** and **c**.  
- **Select Yunbo Hotel**: As the only valid option after eliminating others.  

## Cautions
- **Condition a** mapping is ambiguous; rely on feedback to avoid incorrect selections.  
- **Condition b** (train arrival) may suggest Hechuan Hotel, but **a = true** takes precedence.  
- **Condition c** (5 nights) is true but irrelevant if **a** is evaluated first.  
- Always validate against environment feedback to adjust decisions dynamically.  

Current observations and environment feedback always override this skill.