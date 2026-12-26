# Hotel Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions (a, b, c) and default rules (d, e, f) in the specified evaluation order.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions `a` (meeting before 09:00), `b` (train arrival), and `c` (three consecutive nights) sequentially.
2. **Condition `b` Priority**: If `b` is true (train arrival), select **Hechuan Hotel** while excluding **Songting Hotel**.
3. **Default Rule**: If all conditions `a`, `b`, and `c` are false, use the default rule based on `d` (arrival time), `e` (first visit), and `f` (number of travelers).

## Retrieved Lessons
- **Condition `b` Handling**: When `b` is true (train arrival), **Hechuan Hotel** is the required choice, and **Songting Hotel** is excluded.
- **Evaluation Order**: Always prioritize `a → b → c`. If `a` is true, defer to its prioritization logic; if `b` is true, use its selection.
- **Default Rule**: Only applies if all three conditions (`a`, `b`, `c`) are false. For this case, `b` is true, so the default is not used.

## Execution Checklist
1. **Check Condition `a`**: Is the meeting strictly before 09:00?  
   - **Answer**: No (meeting at 14:00).
2. **Check Condition `b`**: Is the lead guest's final intercity leg a train?  
   - **Answer**: Yes (high-speed train).
3. **Check Condition `c`**: Does the booking cover at least three consecutive nights?  
   - **Answer**: No (only one night).
4. **Apply Rule for `b`**: Since `b` is true, select **Hechuan Hotel** and exclude **Songting Hotel**.
5. **Verify Default Rule**: Not needed, as `b` is true.

## Cautions
- **Train Arrival Exclusion**: **Songting Hotel** is excluded when `b` is true.
- **Evaluation Order**: Always respect `a → b → c` sequence. Do not override `b` if it is the first true condition.
- **Default Rule**: Only use if all conditions (`a`, `b`, `c`) are false. In this case, `b` is true, so the default is not applied.

Current observations and environment feedback always override this skill.