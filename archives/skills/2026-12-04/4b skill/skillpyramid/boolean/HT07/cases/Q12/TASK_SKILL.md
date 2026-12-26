# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions related to meeting times, transportation mode, stay duration, and arrival time.

## Possible Strategies
Evaluate the three conditions in order (a, b, c) and apply the first true condition. If none are true, use the default. Conditions relate to meeting time, transportation type, stay duration, and arrival time.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** If true, the hotel is **Hechuan Hotel** (HT-ht07-h17).
- **Condition b (train arrival):** If true and combined with condition d (arrival after 22:00), the hotel is **Hechuan Hotel** (HT-ht07-h14).
- **Condition d (arrival after 22:00):** If true, the hotel is **Yunbo Hotel** (HT-ht07-h15).
- **Condition c (three nights):** If true, the hotel is **Hechuan Hotel** (HT-ht07-h14).

## Execution Checklist
1. **Check condition a (meeting before 09:00):**  
   - The lead guest's first meeting is at 08:59, which is before 09:00. **Condition a is true**.  
   - Apply the hotel associated with condition a: **Hechuan Hotel**.

2. **Check condition b (train arrival):**  
   - The lead guest arrives by coach, so **condition b is false**.

3. **Check condition c (three nights):**  
   - The booking covers 3 consecutive nights. **Condition c is true**, but condition a is already true and takes precedence.

4. **Check condition d (arrival after 22:00):**  
   - The arrival is at 21:59, which is before 22:00. **Condition d is false**.

5. **Default:**  
   - If none of the conditions are true, use the default (e.g., **Qinglan Hotel**). However, condition a is true, so the default is not used.

## Cautions
- Ensure conditions are evaluated in strict order. Conflicting skill mappings require prioritization based on condition priority.
- If the lead guest arrives by coach (condition b is false), condition a takes precedence.
- Always verify arrival time and transportation mode against the cutoffs.