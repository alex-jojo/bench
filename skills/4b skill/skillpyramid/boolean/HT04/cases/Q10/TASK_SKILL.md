# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, evaluating conditions related to meeting times, transportation mode, booking duration, arrival timing, first visit, and group size.

## Possible Strategies
Evaluate the six conditions (a-f) in order to determine the correct hotel. The first true condition dictates the selection, with the default used if none apply. Key factors include meeting time (a), transportation mode (b), booking duration (c), arrival timing (d), first visit (e), and group size (f).

## Retrieved Lessons
- **HT-ht04-h04**: When the lead guest arrives by train (b = true) and has a meeting before 09:00 (a = true), the hotel is **Yunbo Hotel**. However, this example was incorrect, indicating the need to prioritize other conditions.
- **HT-ht04-h06**: If a meeting starts before 09:00 (a = true), the required hotel is **Hechuan Hotel**. This aligns with the example where the meeting starts at 08:30 (a = true) and the correct hotel is Hechuan.
- **HT-ht04-h09**: The first true condition (a) may not directly map to Yunbo Hotel, suggesting the correct hotel is determined by the first true condition's specific criteria.
- **HT-ht04-h15**: When a meeting starts before 09:00 (a = true), **Songting Hotel** is the required contract hotel, but this may vary based on untested assumptions.

## Execution Checklist
1. **Check Meeting Time (a)**: 
   - The lead guest's first meeting starts at 08:59 on the day after check-in. Since 08:59 is before 09:00, **a = true**.
2. **Check Transportation Mode (b)**: 
   - The lead guest arrives by a conventional passenger train. **b = true**.
3. **Check Booking Duration (c)**: 
   - The booking covers 3 consecutive nights. **c = true**.
4. **Check Arrival Timing (d)**: 
   - The hotel arrival is at 21:59, which is before 22:00. **d = false**.
5. **Check First Visit (e)**: 
   - The lead guest has visited the city before. **e = false**.
6. **Check Group Size (f)**: 
   - The trip includes at least two travelers. **f = true**.

**First True Condition**: **a = true** (meeting before 09:00). This condition takes precedence and determines the hotel selection.

## Cautions
- Ensure conditions are evaluated in strict order. Conflicting examples in retrieved skills may require further clarification on policy specifics.
- If the first true condition (a) is true, prioritize hotels that accommodate early check-ins and meeting requirements. 
- Verify that the first true condition aligns with the hotel's availability and meeting requirements. 
- If the first true condition is not clear, consider the default (fourth option) based on arrival timing (d) or other untested conditions.

Current observations and environment feedback always override this skill.