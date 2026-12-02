# Hotel Selection for Train Arrival and Meeting Time

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the lead guest's train arrival (condition `b = true`) and meeting schedule (condition `a = false`), following the priority order of conditions.

## Possible Strategies
1. Evaluate conditions in priority order: **a → b → c → d**.
2. Check if the meeting starts before 09:00 (condition `a`). Since the meeting starts at 09:00, this condition is **false**.
3. Verify the lead guest's train arrival (condition `b = true`). This triggers the Qinglan Hotel selection.
4. Confirm the booking covers three consecutive nights (condition `c = true`) and arrival time (condition `d = true`), but these are lower priority than `b`.
5. If all conditions are false, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **hotel-selection-train-arrival**: When `b = true`, Qinglan Hotel is selected regardless of other conditions (as long as higher-priority conditions like `a` are false).
- **HT-ht01-h09**: Train arrival (`b = true`) overrides lower-priority conditions like `c` or `d`.
- **HT-ht01-h04**: Condition `a` (meeting before 09:00) maps to Hechuan Hotel, but this is **not applicable** here since the meeting starts at 09:00.

## Execution Checklist
- **Check condition `a`**: Meeting starts at 09:00 → **false** (09:00 is not strictly before 09:00).
- **Check condition `b`**: Lead guest arrives by train → **true** (conventional passenger train).
- **Check condition `c`**: Booking covers 3 nights → **true**, but lower priority than `b`.
- **Check condition `d`**: Arrival at 22:00 → **true**, but lower priority than `b`.
- **Select hotel**: Since `b = true` and higher-priority conditions (`a`) are false, select **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in strict priority order (`a > b > c > d`).
- Train arrival (`b = true`) overrides meeting time logic (`a`) even if `c` or `d` are true.
- Do not select Hechuan Hotel if `a` is false, as it is only valid when `a = true`.

Current observations and environment feedback always override this skill.