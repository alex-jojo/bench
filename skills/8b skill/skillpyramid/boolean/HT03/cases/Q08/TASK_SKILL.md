# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions and trip parameters.

## Possible Strategies
1. Evaluate conditions in the order: a → b → c → d → e → f
2. Prioritize conditions related to arrival method, meeting timing, and stay duration
3. Use the first true condition to select the hotel
4. If all conditions are false, use the default option

## Retrieved Lessons
- When condition **a** (meeting before 09:00) is true, **Yunbo Hotel** is incorrect (HT-ht03-h15)
- When condition **b** (train arrival) is true, **Qinglan Hotel** is incorrect (HT-ht03-h14)
- When condition **a** is true, **Hechuan Hotel** is incorrect (HT-ht03-h06)
- When condition **b** is true, **Yunbo Hotel** is prioritized (train-arrival-hotel-selector)

## Execution Checklist
1. Check if **a** is true (meeting at 08:59 or earlier): 
   - In this case, the meeting starts at 09:30 → **a is false**
2. Check if **b** is true (train arrival): 
   - The trip uses a flight → **b is false**
3. Check if **c** is true (three consecutive nights): 
   - The stay is one night → **c is false**
4. Check if **d** is true (arrival after 22:00): 
   - Arrival is at 19:30 → **d is false**
5. Check if **e** is true (first visit): 
   - The lead guest is visiting for the first time → **e is true**
6. Check if **f** is true (multiple travelers): 
   - Only the lead guest is traveling → **f is false**

Since **e** is the first true condition (and the only true condition), select the hotel associated with **e**. Based on feedback from HT-ht03-h15 and HT-ht03-h14, **Qinglan Hotel** is ruled out when **b** is true, but **e** being true suggests a different mapping. However, the default option (when all conditions are false) is **Songting Hotel** based on HT-ht03-h09.

## Cautions
- The evaluation order is critical: **a** > **b** > **c** > **d** > **e** > **f**
- Arrival times must be interpreted strictly according to the local time
- The default option (Songting Hotel) is used only when all conditions are false
- Feedback from previous instances may not directly apply to this scenario due to differences in conditions

Current observations and environment feedback always override this skill.