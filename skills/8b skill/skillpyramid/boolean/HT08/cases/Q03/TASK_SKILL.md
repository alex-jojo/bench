# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in order. If all are false, use the default option.

## Possible Strategies
1. Check if the first meeting starts strictly before 09:00 (condition a). In this case, the meeting is at 08:59, so **a = true**.
2. Verify the lead guest's arrival method. Since they arrived by an intercity coach, **b = false**.
3. Confirm the booking covers three consecutive nights (**c = true**).

## Retrieved Lessons
- When **a = true**, select **Songting Hotel** (from `hotel-selection-a`).
- When **c = true**, **Hechuan Hotel** is a candidate (from `HT-ht08-h07` and `HT-ht08-h10`), but **a takes priority** in the evaluation order.
- The lead guest's prior visit (**e = false**) and coach arrival (**b = false**) do not override condition **a**.

## Execution Checklist
- **Condition a**: Meeting at 08:59 → **true** → Select **Songting Hotel**.
- **Condition b**: Coach arrival → **false** → Skip.
- **Condition c**: 3 nights → **true**, but **a is already true** → No further action needed.
- **Default**: Only used if all conditions are false.

## Cautions
- Conditions are evaluated in strict order (a > b > c). Even if **c is true**, **a takes precedence**.
- The lead guest's prior visit (**e = false**) and coach arrival (**b = false**) do not affect the outcome here.
- Ensure the selected hotel aligns with the first true condition in the evaluation sequence.

Current observations and environment feedback always override this skill.