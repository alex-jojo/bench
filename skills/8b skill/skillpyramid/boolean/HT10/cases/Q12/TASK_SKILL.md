# Condition-Based Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the first true condition among a (early meeting), b (train arrival), c (three consecutive nights), d (arrival after 22:00), e (first visit), and f (group size). If all are false, use the default.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.
2. For condition a (meeting before 09:00):
   - If true and b (train arrival) is false, select **Hechuan Hotel**.
3. For condition c (three consecutive nights):
   - If true and a/b are false, select **Qinglan Hotel**.
4. For condition d (arrival after 22:00) and e (first visit):
   - If both true and a/b/c are false, exclude **Hechuan Hotel**.
5. Default: Use the last known valid mapping from condition evaluation.

## Retrieved Lessons
- **Condition a priority**: When a is true, it overrides b/c unless explicitly overridden (e.g., by feedback).
- **Hechuan exclusion**: Avoid selecting Hechuan Hotel when d is true and a/b/c are false.
- **Qinglan mapping**: Select Qinglan Hotel only if c is the first true condition.

## Execution Checklist
- **Check condition a**: Meeting starts at 08:59 → **true**.
- **Check condition b**: Arrived by coach → **false**.
- **Check condition c**: 3 consecutive nights → **true**, but a is already true.
- **Check condition d**: Arrival at 21:59 → **false**.
- **Check condition e**: Not first visit → **false**.
- **Check condition f**: Only one person → **false**.
- **First true condition**: **a** (meeting before 09:00).
- **Apply mapping for a**: Since b is false, select **Hechuan Hotel**.
- **Validate exclusions**: No d/e overrides apply.

## Cautions
- Prioritize condition a over b/c unless feedback explicitly overrides.
- Exclude Hechuan Hotel when d is true and a/b/c are false.
- Ensure no conflicting mappings (e.g., c being true but not first) override a's priority.
- Default logic only applies if all conditions are false.

Current observations and environment feedback always override this skill.