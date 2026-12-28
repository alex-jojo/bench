# Determine Promotion Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes and predefined conditions.

## Possible Strategies
Evaluate the order's attributes against the three ordered conditions. The first true condition determines the promotion. If none are true, apply the default "No promotion".

## Retrieved Lessons
- **Condition Priority**: Order day (f) is a critical factor. If true, "Free shipping" is applied if it is the first true condition.
- **Fact Usage**: Each of the six facts (a-f) is used exactly once across the three conditions.
- **Example Insight**: When the order is placed on Saturday (f), "Free shipping" is the correct promotion if f is the first true condition.

## Execution Checklist
1. **Check Condition f (Order Day)**: If the order is placed on Saturday or Sunday, apply "Free shipping".
2. **Check Other Conditions**: If f is false, evaluate subsequent conditions in order. For example:
   - Check if the subtotal (d) is ≥ CNY 200 → "CNY 20 off".
   - Check if the order includes a store-brand item (e) → "Double points".
3. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- **Condition Order**: The order of conditions is critical. Ensure the first true condition is evaluated first.
- **Fact Mapping**: All six facts (a-f) must be used exactly once across the three conditions.
- **Ambiguity**: If multiple conditions could be true, the first one in the ordered sequence applies.

Current observations and environment feedback always override this skill.