# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating conditions related to arrival time, meeting schedule, and travel method.

## Possible Strategies
Evaluate the three conditions in order (a, b, c) to determine the first true condition. If none are true, use the default. Each condition uses specific facts about the trip, such as meeting time, arrival method, and stay duration.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** When a meeting starts strictly before 09:00 on the morning after check-in, the hotel is determined by this condition. If the lead guest is traveling alone (f is false), the hotel is **Yunbo Hotel** (confirmed by HT-ht10-h18).
- **Condition b (train arrival):** If the lead guest arrives by train (b is true), the hotel is determined by this rule. However, in this case, the lead guest arrives by coach (b is false), so this condition is not applicable.
- **Condition c (three consecutive nights):** If the booking covers three consecutive nights, the hotel is determined by this condition. However, since condition a is true, this condition is not evaluated.

## Execution Checklist
1. **Check condition a:**  
   - Meeting starts before 09:00 on the morning after check-in (08:59 is true).  
   - Lead guest is traveling alone (f is false).  
   - **Condition a is true**, so the hotel is determined by this rule.

2. **Apply condition a rule:**  
   - When a meeting starts before 09:00 and the lead guest is traveling alone, the hotel is **Yunbo Hotel** (confirmed by HT-ht10-h18).

3. **Verify other conditions (b, c):**  
   - Condition b (train arrival) is false (arrival by coach).  
   - Condition c (three consecutive nights) is true, but since condition a is true, this is not evaluated.

## Cautions
- Ensure all facts are correctly applied to the conditions.  
- Verify that the first true condition is evaluated before proceeding to the next.  
- If the submitted hotel is incorrect, re-evaluate the conditions and consider other factors (e.g., arrival time, travel method).  

Current observations and environment feedback always override this skill.