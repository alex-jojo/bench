# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a → b → c in order using trip facts, select corresponding hotel; default if all false.

## Possible Strategies
1. Check if condition `a` (meeting before 09:00) is true. In this case, the meeting is at 14:00, so `a` is false.
2. Check condition `b` (train intercity arrival). The lead guest arrives via high-speed train, so `b` is true.
3. Since `b` is true and evaluated before `c` (three consecutive nights, which is false), select **Hechuan Hotel** as per condition `b`.

## Retrieved Lessons
- **HT-ht11-h20**: Selects Hechuan Hotel when lead guest arrives via intercity train (condition `b = true`) after verifying the condition evaluation order.
- **HT-ht11-h18**: Confirms train arrival (b = true) triggers Hechuan Hotel selection even if other conditions like `c` are false.
- **HT-ht11-h02**: Highlights that arrival after 22:00 (d = true) selects Qinglan Hotel, but this is overridden by earlier conditions.

## Execution Checklist
- **Check condition `a`**: Meeting at 14:00 → false.
- **Check condition `b`**: High-speed train arrival → true. Select **Hechuan Hotel**.
- **Verify no higher-priority conditions**: `a` is false, `c` is false, so `b` is the first true condition.
- **Ensure trip parameters**: 3 travelers (f = true), lead guest has visited before (e = false), one-night stay (c = false).

## Cautions
- Prioritize `a → b → c` order strictly. Even if `d` is true (arrival at 00:20 next day), `b` takes precedence.
- Confirm `b` is true (train arrival) and no earlier conditions apply before selecting Hechuan Hotel.
- Default selection only applies if all conditions are false, which is not the case here.

Current observations and environment feedback always override this skill.