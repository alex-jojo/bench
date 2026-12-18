# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions in a strict order (a → b → c) and applying the first true condition or default.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a). If true, select Songting Hotel.
2. If condition a is false, check if the lead guest arrives via train (condition b). If true, select Hechuan Hotel.
3. If conditions a and b are false, check if the booking covers three consecutive nights (condition c). If true, select Qinglan Hotel.
4. If all conditions are false, use the default selection.

## Retrieved Lessons
- **HT-ht11-h05**: When condition `a` (meeting before 09:00) is true, Songting Hotel is the default selection.
- **HT-ht11-h20**: If condition `b` (train arrival) is true and no higher-priority conditions apply, Hechuan Hotel is selected.
- **HT-ht11-h02**: If conditions `a`, `b`, and `c` are false but condition `d` (arrival after 22:00) is true, Qinglan Hotel is selected.

## Execution Checklist
- **Check condition a**: The first meeting starts at 08:59, which is strictly before 09:00. This makes condition `a` true.
- **Apply condition a rule**: Since `a` is true, select **Songting Hotel** as the default.
- **Verify no higher-priority conditions**: Ensure conditions `b` and `c` are not true before `a`. While the lead guest arrives by train (b = true) and the stay is 3 nights (c = true), condition `a` takes precedence in the evaluation order.
- **Final selection**: Confirm **Songting Hotel** is chosen based on the first true condition (`a`).

## Cautions
- **Condition priority**: Always follow the strict evaluation order (a → b → c). Even if `b` and `c` are true, `a` overrides them.
- **Arrival time cutoff**: The arrival at 21:59 falls before the 22:00 cutoff for condition `d`, so it does not apply.
- **Lead guest's prior visit**: The lead guest has visited before (e = false), but this does not affect the evaluation of conditions `a`, `b`, or `c`.

Current observations and environment feedback always override this skill.