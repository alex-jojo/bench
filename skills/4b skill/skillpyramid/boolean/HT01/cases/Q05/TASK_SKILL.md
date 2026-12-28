# Hotel Selection Based on First True Condition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the first true condition in the evaluation sequence (a → b → c) and the company's travel policy.

## Possible Strategies
Evaluate the conditions in order: a (meeting time), b (train arrival), c (nights). Use the first true condition's hotel. If none are true, use the default.

## Retrieved Lessons
- **HT-ht01-h10**: Use the first true condition in the evaluation sequence. If none are true, use the default.
- **hotel-selection-train-arrival**: Select Yunbo Hotel when the lead guest's final intercity leg is a train (condition b is true).
- **HT-ht01-h03**: Select Qinglan Hotel when condition a is true (meeting before 09:00).

## Execution Checklist
1. **Check Condition a**:  
   - Meeting time: 08:45 (before 09:00) → **true**.  
   - **Apply hotel for condition a**: Qinglan Hotel.  

2. **Check Condition b**:  
   - Final intercity leg: flight → **false**.  

3. **Check Condition c**:  
   - Trip duration: 1 night → **false**.  

4. **Default Selection**:  
   - All conditions (a, b, c) are false → **not applicable** (condition a is true, so default is skipped).

## Cautions
- **Condition a takes precedence** over other conditions if true.  
- Ensure the selected hotel aligns with the company's policy and is within budget.  
- If the first true condition is unclear, prioritize the hotel that matches the most relevant policy rule.  

Current observations and environment feedback always override this skill.