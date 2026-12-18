# Hotel Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions in the order a → b → c → d → e → f and applying the first true condition or default.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a). If true, select Songting Hotel.
2. If condition a is false, verify if the lead guest arrives via train (condition b). If true, select Hechuan Hotel.
3. If conditions a and b are false, confirm if the stay spans three consecutive nights (condition c). If true, apply specific rules.
4. If conditions a, b, and c are false, check if arrival is at or after 22:00 (condition d). If true, select Qinglan Hotel.
5. If all prior conditions are false, use the default selection based on other factors.

## Retrieved Lessons
- **ht-ht11-h05**: Meeting start time before 09:00 (a = true) triggers Songting Hotel selection.
- **HT-ht11-h20**: Train arrival (b = true) selects Hechuan Hotel when it is the first true condition.
- **HT-ht11-h06**: Three-night stay (c = true) influences selection but is overridden by earlier conditions.
- **HT-ht11-h02**: Arrival after 22:00 (d = true) triggers Qinglan Hotel selection if prior conditions are false.
- **HT-ht11-h12**: Strict a → b → c evaluation order is critical for decision-making.

## Execution Checklist
- **Check condition a**: Meeting starts at 09:30 → **false**.
- **Check condition b**: Lead guest arrives via high-speed train → **true** (train = true for b).
- **Check condition c**: Stay is one night → **false**.
- **Check condition d**: Arrival at 19:30 → **false** (before 22:00).
- **Check condition e**: Lead guest has visited before → **false**.
- **Check condition f**: Only one person traveling → **false**.

**First true condition**: `b` (train arrival).  
**Selected Hotel**: Hechuan Hotel (per HT-ht11-h20).

## Cautions
- Ensure all six facts are used exactly once in condition evaluation.
- Prioritize condition evaluation order strictly (a → b → c → d → e → f).
- Train arrival (b = true) overrides other factors when true.
- Verify arrival time and meeting start time against exact cutoffs (e.g., 09:00, 22:00).

Current observations and environment feedback always override this skill.