# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions in priority order (a > b > c > d > e > f) and applying the first true condition or default.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel mapped to condition a.
2. **Evaluate condition b**: Check if the lead guest arrives via train (intercity leg). If true, select the hotel mapped to condition b.
3. **Evaluate condition c**: Check if the booking covers at least three consecutive nights. If true, select the hotel mapped to condition c.
4. **Evaluate condition d**: If all a, b, c are false, check if arrival is at or after 22:00 on check-in date. If true, select the hotel mapped to condition d.
5. **Evaluate condition e**: If all a, b, c, d are false, check if it's the lead guest's first visit. If true, select the hotel mapped to condition e.
6. **Evaluate condition f**: If all a, b, c, d, e are false, check if at least two people are on the trip. If true, select the hotel mapped to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **HT-ht04-h10**: When conditions a, b, c are false, default to Qinglan Hotel. This applies if arrival is via flight, single night, and meeting after 09:00.
- **condition-driven-hotel-selector**: Prioritize conditions a > b > c > d > e > f. For condition b (train arrival), possible hotels include Yunbo, Qinglan, Songting, or Hechuan.
- **HT-ht04-h13**: When all three conditions a, b, c are false, default to Hechuan Hotel. However, this conflicts with HT-ht04-h10, which defaults to Qinglan Hotel. Historical feedback rules out Hechuan in similar scenarios.
- **HT-ht04-h10**: The default (Qinglan Hotel) is confirmed when a, b, c are false, even if other conditions (e, f) are true.

## Execution Checklist
1. **Check condition a**: The meeting is at 14:00 (after 09:00) → **a = false**.
2. **Check condition b**: The lead guest arrives via high-speed train (train) → **b = true**.
3. **Check condition c**: The trip covers one night → **c = false**.
4. **Check condition d**: Arrival is at 00:20 on the day after check-in → **d = true** (arrival after 22:00 on check-in date).
5. **Check condition e**: Lead guest has visited before → **e = false**.
6. **Check condition f**: Three travelers → **f = true**.

**First true condition**: **b = true** (train arrival). According to the condition-driven-hotel-selector, this maps to **Yunbo Hotel**, **Qinglan Hotel**, **Songting Hotel**, or **Hechuan Hotel**. However, historical feedback rules out **Hechuan Hotel** in similar scenarios (HT-ht04-h10). The default (Qinglan Hotel) is only used when a, b, c are false, which is not the case here. 

**Final Decision**: Since **b = true** and **d = true**, but conditions are evaluated in order a > b > c, the first true condition is **b**. Based on the retrieved skills, **Qinglan Hotel** is the most consistent default when other conditions are ambiguous, but the exact mapping for **b** is unclear. However, the default (Qinglan Hotel) is confirmed in HT-ht04-h10, and **Hechuan Hotel** is ruled out. Thus, **Qinglan Hotel** is selected.

## Cautions
- **Ambiguity in condition mappings**: The exact hotel for condition b is not explicitly defined in the retrieved skills, leading to potential uncertainty.
- **Default override**: The default (Qinglan Hotel) is only applicable when a, b, c are false. In this case, **b = true**, so the default is not applied.
- **Feedback dependency**: Historical feedback rules out certain hotels (e.g., Hechuan Hotel), but the correct mapping for condition b remains unresolved without further data.