# Condition-Order Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on conditions a (early meeting), b (train arrival), c (consecutive nights), and a default fallback. Conditions are evaluated in order: a → b → c → default.

## Possible Strategies
1. **Check condition a**: If the first meeting is before 09:00 (e.g., 08:59), select **Qinglan Hotel**.
2. **Check condition b**: If a is false, verify if the lead guest arrived via train. If true, select **Yunbo Hotel**.
3. **Check condition c**: If b is false, confirm three consecutive nights. If true, select **Hechuan Hotel**.
4. **Default**: If all conditions fail, choose **Qinglan Hotel**.

## Retrieved Lessons
- **condition-order-hotel-mapping**: Prioritizes condition a (meeting before 09:00) over b (train arrival) and c (three consecutive nights). Maps a → Qinglan, b → Yunbo, c → Hechuan, default → Qinglan.

## Execution Checklist
- **Condition a**: Is the first meeting strictly before 09:00? (e.g., 08:59 → **true**)
- **Condition b**: Did the lead guest arrive via train? (intercity coach → **false**)
- **Condition c**: Is the booking for three consecutive nights? (**true**)
- **Decision**: Since condition a is **true**, select **Qinglan Hotel** immediately. Ignore subsequent conditions.

## Cautions
- Conditions must be evaluated in **a → b → c → default** order. Do not skip or reorder.
- The default (**Qinglan Hotel**) is only used if all conditions a, b, c are **false**.
- Verify arrival mode (coach vs. train) and meeting time accuracy to avoid misclassifying conditions.