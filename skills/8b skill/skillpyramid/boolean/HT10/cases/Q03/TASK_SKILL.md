# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions in order of priority (a > b > c) and applying exclusion rules.

## Possible Strategies
1. Check if condition `a` (meeting before 09:00) is true
2. If `a` is true, apply priority rules from condition-a-priority-rules (Yunbo > Qinglan > Songting) and exclude Hechuan Hotel
3. If `a` is false, evaluate condition `b` (train arrival type)
4. If `b` is true, select Songting Hotel
5. If both `a` and `b` are false, check condition `c` (3-night booking)
6. If all conditions fail, use default selection

## Retrieved Lessons
- Condition-a-priority-rules: Exclude Hechuan Hotel when `a` is true; prioritize Yunbo > Qinglan > Songting
- HT-ht10-h05: Explicitly exclude Hechuan Hotel for condition `a` trips
- HT-ht10-h07: Qinglan Hotel is an alternative when first visit (e) and group size (f) are true

## Execution Checklist
1. **Verify condition `a`**: Confirm meeting starts at 08:59 (strictly before 09:00) on check-in day
2. **Check condition `b`**: Lead guest arrives by intercity coach (b = false)
3. **Confirm condition `c`**: Booking covers 3 consecutive nights (c = true)
4. **Apply priority rules**: Since `a` is true, use Yunbo Hotel (highest priority) from condition-a-priority-rules
5. **Exclude Hechuan Hotel**: As per condition-a-priority-rules when `a` is true
6. **Final selection**: Yunbo Hotel meets all criteria when `a` is true and other conditions are false

## Cautions
- Condition `a` takes priority over all other conditions
- Hechuan Hotel is explicitly excluded when `a` is true
- Ensure no conflicting conditions (like `d`) override `a`
- Verify all conditions in order before applying priority rules

Current observations and environment feedback always override this skill.