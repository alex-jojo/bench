# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions and trip details.

## Possible Strategies
1. Evaluate conditions in order: a (early meeting), b (train arrival), c (3+ nights).
2. If condition a is true, select Qinglan Hotel (H20) or Hechuan Hotel (H11) based on conflicting evidence.
3. If condition b is true, select Hechuan Hotel (H05) or Yunbo Hotel (H16) based on conflicting evidence.
4. If condition c is true, no direct mapping exists in retrieved skills, but the default applies if all conditions are false.
5. If all conditions are false, use the default option (Songting Hotel, based on elimination).

## Retrieved Lessons
- **HT-ht05-h02**: Condition a → Qinglan Hotel (H20).
- **HT-ht05-h05**: Condition b → Hechuan Hotel (H05).
- **HT-ht05-h11**: Condition a → Hechuan Hotel (H11).
- **HT-ht05-h16**: Condition b → Yunbo Hotel (H16).
- **HT-ht05-h20**: Condition a → Qinglan Hotel (H20).

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00?  
   - **Result**: False (meeting at 09:00).
2. **Check condition b**: Lead guest's intercity leg is a train?  
   - **Result**: False (arrived by coach).
3. **Check condition c**: Booking covers at least three consecutive nights?  
   - **Result**: True (3 nights).
4. **Apply default**: All conditions false?  
   - **Result**: No (condition c is true).

## Cautions
- Conditions a and b have conflicting mappings (Qinglan vs. Hechuan, Hechuan vs. Yunbo).
- No direct mapping for condition c in retrieved skills.
- Default option (Songting Hotel) is inferred by elimination.
- Prioritize condition order: a > b > c.

Current observations and environment feedback always override this skill.