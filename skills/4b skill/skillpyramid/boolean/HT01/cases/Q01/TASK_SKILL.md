# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, c in sequence. If none are true, use the default.

## Possible Strategies
Evaluate conditions a (meeting time), then b (train arrival), then c (nights). Apply the first true condition's rule. If none are true, use the default.

## Retrieved Lessons
- **Condition a (meeting time):** Select Qinglan Hotel if the meeting starts before 09:00 on the morning after check-in.
- **Condition b (train arrival):** Select Yunbo Hotel if the lead guest's final intercity leg is a train.
- **Condition c (nights):** Select Hechuan Hotel if the stay covers at least three consecutive nights.
- **Default:** Use the default hotel if none of the conditions are met.

## Execution Checklist
1. **Check Condition a:**  
   - Meeting starts strictly before 09:00 on the morning after check-in.  
   - In this scenario, the meeting is at 08:30, which satisfies condition a.  
   - **Result:** Condition a is true → Select Qinglan Hotel.

2. **Check Condition b (if a is false):**  
   - Lead guest's final intercity leg is a train.  
   - In this scenario, the arrival is via high-speed train → condition b is true.  
   - **Result:** Condition b is true → Select Yunbo Hotel.  
   - **Note:** Since condition a is already true, this step is not executed.

3. **Check Condition c (if a and b are false):**  
   - Stay covers at least three consecutive nights.  
   - In this scenario, the stay is for 3 nights → condition c is true.  
   - **Result:** Condition c is true → Select Hechuan Hotel.  
   - **Note:** This step is not executed as condition a is true.

4. **Default:**  
   - If none of the conditions are true, select the default hotel (e.g., Songting Hotel).

## Cautions
- Conditions must be evaluated in strict order: a → b → c.  
- Ensure all facts are applied correctly to avoid conflicts.  
- If condition a is true, it overrides conditions b and c.  
- The lead guest's first visit (condition e) and arrival time (condition d) are not part of the three ordered conditions but may influence the final decision if other conditions are false.  

Current observations and environment feedback always override this skill.