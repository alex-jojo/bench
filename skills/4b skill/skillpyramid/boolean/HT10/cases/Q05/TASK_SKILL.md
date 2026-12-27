# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating conditions related to arrival time, transportation method, meeting schedule, and group size.

## Possible Strategies
Evaluate the conditions in order: check if the meeting starts before 09:00 (condition a), then if the lead guest arrives by train (condition b), then if the booking covers three consecutive nights (condition c). Use the first true condition to select the hotel; if none are true, use the default.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** When true, the hotel is determined by this rule. In the example where a was true (meeting at 08:30), the correct hotel was Hechuan Hotel. This suggests that a maps to Hechuan Hotel.
- **Condition b (train arrival):** If true, the hotel is determined by this rule. However, in this case, the lead guest arrives by coach (b is false).
- **Condition c (three nights):** If true, the hotel is determined by this rule. However, since a is true, this condition is not evaluated.
- **Default:** If none of the conditions are true, the default hotel (Qinglan Hotel) is selected.

## Execution Checklist
1. **Check condition a:**  
   - Meeting starts strictly before 09:00 on the morning after check-in.  
   - In this case, the meeting is at 08:59, which satisfies condition a (true).  
   - **Select Hechuan Hotel** based on the example where a was true (meeting at 08:30) and the correct hotel was Hechuan.

2. **Check condition b (if a is false):**  
   - Lead guest arrives by train (condition b is true).  
   - In this case, the lead guest arrives by coach (b is false), so this step is skipped.

3. **Check condition c (if a and b are false):**  
   - Booking covers at least three consecutive nights (true).  
   - Since a is true, this step is not executed.

4. **Default (if all conditions are false):**  
   - Use Qinglan Hotel.  
   - However, since condition a is true, the default is not used.

## Cautions
- Ensure conditions are evaluated in order.  
- Verify that all facts (a-f) are applied correctly.  
- Cross-reference with retrieved skills for condition-specific mappings.  
- The correct hotel for condition a is Hechuan Hotel based on the example where a was true and the correct hotel was Hechuan.  
- If the meeting time is before 09:00, prioritize Hechuan Hotel unless other conditions override it.  
- The default (Qinglan Hotel) is only used if none of the conditions are true.