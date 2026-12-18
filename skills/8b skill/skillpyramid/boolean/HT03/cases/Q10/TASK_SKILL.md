# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the hotel based on the company's travel policy by evaluating conditions in order (a → b → c) and selecting the hotel corresponding to the first true condition. If all conditions are false, choose the default option.

## Possible Strategies
1. **Check Condition a**: A meeting starts strictly before 09:00 on the morning after check-in. If true, select **Songting Hotel** (as confirmed by HT-ht03-h09).
2. **Check Condition b**: Lead guest arrives via train. If true, prioritize **Yunbo Hotel** (per train-arrival-hotel-selector) unless overridden by condition a.
3. **Check Condition c**: Booking covers at least three consecutive nights. If true, evaluate further conditions.
4. **Default**: If all conditions are false, select **Songting Hotel**.

## Retrieved Lessons
- **train-arrival-hotel-selector**: When condition b (train arrival) is true, **Yunbo Hotel** is prioritized. However, if condition a is also true, it overrides b.
- **HT-ht03-h09**: When condition a (meeting before 09:00) is true, the required hotel is **Songting Hotel**.
- **HT-ht03-h15**: When condition a is true, **Yunbo Hotel** is invalid, confirming **Songting Hotel** as the correct choice for a true condition a.
- **HT-ht03-h14**: When condition b is true, **Qinglan Hotel** is invalid, reinforcing that **Yunbo Hotel** is the valid option for train arrivals unless overridden.

## Execution Checklist
1. **Check Condition a**: Confirm meeting starts at 08:59 (before 09:00). This is true.
2. **Apply Condition a Rule**: Since a is true, select **Songting Hotel** (per HT-ht03-h09).
3. **Verify Overrides**: Ensure no other conditions (b, c) override a. Condition b is true, but a is evaluated first and takes precedence.
4. **Default Check**: If all conditions were false, default to **Songting Hotel**.

## Cautions
- **Condition Order**: Always evaluate conditions in strict order (a → b → c). Even if multiple conditions are true, the first true condition determines the hotel.
- **Override Rules**: When condition a is true, it invalidates hotels associated with other conditions (e.g., Yunbo Hotel for b).
- **Feedback Validation**: Ensure feedback from historical submissions (e.g., HT-ht03-h15) is respected to avoid incorrect selections.

Current observations and environment feedback always override this skill.