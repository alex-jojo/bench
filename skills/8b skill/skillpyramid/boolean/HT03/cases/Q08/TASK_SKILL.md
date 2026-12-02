# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy conditions and lead guest attributes.

## Possible Strategies
Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three-night stay) in order. If all are false, use the default selection. The lead guest's first visit status (e) and arrival time (d) are considered in the default logic.

## Retrieved Lessons
- When condition `a` is true, select **Hechuan Hotel** or **Songting Hotel** depending on the workflow (condition-a-hechuan-hotel, HT-ht03-h15)
- When condition `b` is true (train arrival), select **Yunbo Hotel** (condition-b-yunbo-hotel)
- When condition `d` (arrival at or after 22:00) is true, select **Yunbo Hotel** (HT-ht03-h11)
- When all conditions a, b, c are false, default to **Qinglan Hotel** (HT-ht03-h11)

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the day after check-in?  
   - **No** (meeting starts at 09:30) → Condition a is false

2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - **No** (flight arrival) → Condition b is false

3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - **No** (one-night stay) → Condition c is false

4. **Evaluate default**: Since all conditions a, b, c are false, apply the default selection  
   - **Default selection**: Qinglan Hotel (HT-ht03-h11)

## Cautions
- Ensure arrival time cutoffs (22:00) are correctly enforced for condition d
- Verify the lead guest's first visit status (e) is considered in default logic
- The default selection applies only when all conditions a, b, c are false
- Train arrivals (condition b) override other conditions when true

Current observations and environment feedback always override this skill.