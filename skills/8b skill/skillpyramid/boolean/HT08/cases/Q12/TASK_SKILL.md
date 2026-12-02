# Hotel Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the hotel based on the first true condition in the evaluation sequence `a → b → c` or the default when all conditions are false.

## Possible Strategies
1. Evaluate conditions in order: `a` (meeting before 09:00), `b` (train arrival), `c` (three consecutive nights).
2. If `a` is true, prioritize hotels aligned with early morning meetings.
3. If `b` is true, prioritize hotels for train arrivals.
4. If `c` is true, select **Hechuan Hotel** as per historical feedback.
5. If all conditions are false, use the default **Hechuan Hotel**.

## Retrieved Lessons
- **Condition `c` (three consecutive nights)**: When true, **Hechuan Hotel** is selected (HT-ht08-h10). Historical feedback confirms **Qinglan Hotel** is excluded in this scenario.
- **Default fallback**: **Hechuan Hotel** is used when all conditions fail (condition-a-hotel-selector).
- **Evaluation order**: Strict adherence to `a → b → c` ensures policy alignment (HT-ht08-h10).

## Execution Checklist
- **Check condition `a`**: Meeting starts at 09:00 (false).  
- **Check condition `b`**: Arriving by intercity coach (false).  
- **Check condition `c`**: Booking spans 3 consecutive nights (true).  
- **Select hotel**: Use **Hechuan Hotel** for condition `c` (confirmed by HT-ht08-h10).  

## Cautions
- Ensure conditions are evaluated in strict order (`a → b → c`).  
- **Hechuan Hotel** is the default and may be selected if multiple conditions apply.  
- Exclude **Qinglan Hotel** when condition `c` is true (historical feedback).  

Current observations and environment feedback always override this skill.