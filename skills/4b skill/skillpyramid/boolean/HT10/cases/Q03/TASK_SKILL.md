# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, evaluating conditions related to meeting time, transportation method, stay duration, and first-time visits.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. The first true condition determines the hotel. If none are true, use the default. Conditions involve meeting time, transportation type, stay duration, and first-time visit.

## Retrieved Lessons
- **Condition a (meeting before 09:00 on day after check-in)**: When true and combined with a first visit (e), the hotel is **Yunbo Hotel** (confirmed by feedback in HT-ht10-h18).
- **Condition b (train arrival)**: If true, the hotel is **Yunbo Hotel** (HT-ht10-h17).
- **Condition c (three consecutive nights)**: If true, the hotel is **Qinglan Hotel** (HT-ht10-h07).
- **Condition d (arrival after 22:00)**: If true, the hotel is **not Hechuan Hotel** (HT-ht10-h15).

## Execution Checklist
1. **Check condition a**: 
   - Meeting starts strictly before 09:00 on the morning after check-in. 
   - In this case, the meeting is at 08:59, so **a is true**.
   - Since **a is true**, use the rule for condition a.
2. **Check condition e (first visit)**: 
   - The lead guest is visiting the city for the first time, so **e is true**.
   - Combine with condition a's rule to select **Yunbo Hotel**.
3. **Check condition b (train arrival)**: 
   - The lead guest arrives by coach, so **b is false**.
4. **Check condition c (three consecutive nights)**: 
   - The booking covers 3 nights, so **c is true**.
   - However, since **a is already true**, this condition is not evaluated.
5. **Check condition d (arrival after 22:00)**: 
   - Arrival is at 22:00, so **d is true**.
   - However, since **a is already true**, this condition is not evaluated.

## Cautions
- Ensure conditions are evaluated in strict order. 
- Verify that all facts are applied correctly. 
- Avoid conflicts between conditions. 
- The correct hotel is determined by the first true condition. 
- If the first true condition is a (meeting before 09:00 and first visit), the hotel is **Yunbo Hotel**.