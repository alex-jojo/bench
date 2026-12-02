# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy conditions, prioritizing the first true condition.

## Possible Strategies
Evaluate conditions a (meeting time), b (train arrival), and c (nights) in sequence. If any are true, select the corresponding hotel. If none are true, use the default. Conditions are prioritized based on their order of evaluation.

## Retrieved Lessons
- **HT-ht10-h18**: When the lead guest arrives by train (condition b is true), the required hotel is **Yunbo Hotel**.
- **HT-ht10-h20**: When the lead guest arrives by train (condition b is true), the required hotel is **Songting Hotel**.
- **HT-ht10-h19**: If the default condition (d) is true, the hotel is **Qinglan Hotel**, but this was incorrect in the example.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - Meeting at 14:00 → **False**.
2. **Check condition b**: Lead guest's final intercity leg is by train.  
   - High-speed train → **True**.  
   - **Select hotel based on condition b**.
3. **Check condition c**: Booking covers at least three nights.  
   - One night → **False**.
4. **Default**: If all conditions a, b, c are false, use the default.  
   - **Not applicable** here as condition b is true.

## Cautions
- Conflicting retrieved skills (e.g., HT-ht10-h18 vs. HT-ht10-h20) may require re-evaluation of the first true condition's priority.  
- The company's policy for condition b (train arrival) is not explicitly defined, so the correct hotel may depend on additional factors not specified in the task.  
- Always prioritize the first true condition in the evaluation order.  
- If the lead guest arrives by train, **Songting Hotel** is the correct choice based on the example in HT-ht10-h20.  

Current observations and environment feedback always override this skill.