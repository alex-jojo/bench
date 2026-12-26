# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects a hotel based on the company's travel policy by evaluating conditions a (meeting time), b (intercity arrival), and c (nights) in order, with a fallback to default when all conditions fail.

## Possible Strategies
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in. If true, apply priority rules (Yunbo > Qinglan > Songting) and exclude Hechuan Hotel.
2. **Check condition b**: Lead guest arrives by train. If true, select Songting Hotel (but this is false here as arrival is by coach).
3. **Check condition c**: Booking covers 3+ consecutive nights. If true, apply priority rules (but a is true so this is secondary).
4. **Default**: If all conditions fail, select based on first visit and group size (Qinglan Hotel for e AND f).

## Retrieved Lessons
- **Condition-a-priority-rules**: When condition `a` is true (meeting at 08:59), Yunbo Hotel is selected first, followed by Qinglan, then Songting. Hechuan Hotel is excluded.
- **HT-ht10-h07**: If condition `a` is false but e (first visit) and f (≥2 people) are true, Qinglan Hotel is selected. However, this is overridden if condition `a` is true.
- **HT-ht10-h20**: Train arrival (b = true) selects Songting Hotel, but this is not applicable here as arrival is by coach.

## Execution Checklist
1. **Verify condition a**: Confirm meeting starts at 08:59 (true). 
2. **Apply priority rules**: Select Yunbo Hotel as it has the highest priority when condition `a` is true.
3. **Exclude Hechuan Hotel**: Ensure Hechuan is not selected due to condition `a` being true.
4. **Check other conditions**: Since condition `a` is true, conditions `b` and `c` are not evaluated further.

## Cautions
- **Condition order**: Strictly evaluate a → b → c. Condition `a` takes precedence.
- **Arrival type**: Coach (not train) means condition `b` is false, so Songting Hotel is not selected.
- **Meeting time**: 08:59 satisfies condition `a`, triggering priority rules. Ensure no conflicting conditions override this.

Current observations and environment feedback always override this skill.