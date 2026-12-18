# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a (early meeting), b (train arrival), and c (three-night stay) in order. If all conditions are false, use the default option.

## Possible Strategies
1. **Check Condition a**: Verify if the first meeting starts strictly before 09:00 on the day after check-in. In this case, the meeting starts at 08:59, making condition a true.
2. **Check Condition b**: Confirm if the lead guest arrives via a conventional passenger train. The lead guest is arriving by a conventional passenger train, so condition b is true. However, condition a takes precedence due to evaluation order.
3. **Check Condition c**: Ensure the booking covers at least three consecutive nights. The booking is for 3 consecutive nights, so condition c is true. However, condition a overrides this.
4. **Default Option**: If all conditions are false, select the default hotel (Songting Hotel).

## Retrieved Lessons
- **Condition a Priority**: When condition a is true (meeting before 09:00), the correct hotel is **Songting Hotel** (validated in HT-ht03-h09). This overrides other conditions like b (train arrival) or c (three-night stay).
- **Train Arrival Rule**: If condition b is true (train arrival), the hotel is **Yunbo Hotel** (from train-arrival-hotel-selector). However, this only applies if condition a is false.
- **Invalidation of Other Hotels**: Feedback from H15 rules out Yunbo Hotel when condition a is true. Similarly, H14 rules out Qinglan Hotel when condition b is true.

## Execution Checklist
1. **Verify Condition a**: Confirm the meeting starts at 08:59 (before 09:00) on the day after check-in.  
2. **Check Condition b**: Confirm the lead guest arrives via a conventional passenger train.  
3. **Check Condition c**: Confirm the booking spans 3 consecutive nights.  
4. **Apply Priority**: Since condition a is true, prioritize it over b and c.  
5. **Select Hotel**: Choose **Songting Hotel** as the correct option when condition a is true.  

## Cautions
- **Condition Order**: Always evaluate conditions in the order a → b → c. Condition a takes precedence even if other conditions are true.  
- **Default Rule**: Only use the default (Songting Hotel) if all conditions (a, b, c) are false.  
- **Train Arrival Exception**: If condition a is false but condition b is true, select **Yunbo Hotel**. However, this scenario does not apply here.  
- **Feedback Validation**: Historical data shows that **Yunbo Hotel** and **Qinglan Hotel** are invalid under certain conditions (e.g., when a is true). Ensure these are ruled out in your evaluation.  

Current observations and environment feedback always override this skill.