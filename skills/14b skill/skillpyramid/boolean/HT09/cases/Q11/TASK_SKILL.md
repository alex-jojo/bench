# Evaluate Hotel Selection Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the company's travel policy by evaluating conditions in a specific order.

## Possible Strategies
Evaluate conditions in the sequence [a, e AND d, b, c, default] and select the hotel mapped to the first true condition. Use retrieved skills to determine condition truth values and hotel mappings.

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel-selection**: Provides the core logic for evaluating conditions in order.
- **HT-ht09-h12**: Selects Yunbo Hotel when train arrival (b) and first visit (e) are both true.
- **HT-ht09-h20**: Selects Hechuan Hotel when condition d (arrival after 22:00) is the first true condition.
- **HT-ht09-h10**: Maps conditions to hotels as [a → Songting, e AND d → Yunbo, b → Hechuan, c → Qinglan, default → Songting].

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?  
   - In this case: Meeting starts at 09:10 → **False**.
2. **Check condition e AND d**: Is this the lead guest's first visit (e = true) AND arrival after 22:00 (d = true)?  
   - First visit (e = true), arrival at 23:10 (d = true) → **True**.
3. **Map to hotel**: Based on retrieved skill HT-ht09-h10, e AND d maps to **Yunbo Hotel**.
4. **Verify no earlier conditions are true**: Since a is false, proceed to e AND d.

## Cautions
- The condition evaluation order is strict: [a, e AND d, b, c, default].
- Ensure the hotel mapping aligns with the retrieved skills (e.g., HT-ht09-h10's rule for e AND d).
- If conflicting mappings exist (e.g., HT-ht09-h01 vs. HT-ht09-h10), prioritize the mapping from the framework's retrieved lessons (HT-ht09-h10).

Current observations and environment feedback always override this skill.