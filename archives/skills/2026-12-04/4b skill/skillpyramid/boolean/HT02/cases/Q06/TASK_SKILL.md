# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition in the evaluation sequence, prioritizing condition a (meeting before 09:00) over other conditions.

## Possible Strategies
1. Check if condition a (meeting before 09:00) is true. If true, select Songting Hotel via reuse of `select-songting-for-meeting-before-0900`.
2. If condition a is false, evaluate condition b (train arrival). If true, select Hechuan Hotel.
3. If condition b is false, check condition c (three consecutive nights). If true, select Hechuan Hotel.
4. If none of the conditions are true, default to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht02-h01**: When condition a is true, Songting Hotel is selected.
- **HT-ht02-h14**: When condition b (train arrival) is true, Hechuan Hotel is selected.
- **HT-ht02-h18**: When condition c (three consecutive nights) is true, Hechuan Hotel is selected.

## Execution Checklist
- **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
  - Meeting at 08:20 → **True**.  
  - Reuse `select-songting-for-meeting-before-0900` → **Songting Hotel**.  
- **Check condition b**: Lead guest arrives by train → **True**.  
  - However, condition a is evaluated first and overrides this.  
- **Check condition c**: 2 consecutive nights → **False**.  
- **Check condition d**: Arrival at 23:10 (after 22:00) → **True**.  
  - Not applicable as condition a is already true.  
- **Check condition e**: Lead guest has visited before → **False**.  
- **Check condition f**: At least two people → **True**.  
  - Not applicable as condition a is already true.

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).  
- Prioritize condition a over other conditions if it is true.  
- If condition a is false, condition b (train arrival) takes precedence.  
- Ensure the meeting time is strictly before 09:00 (not 09:00 or later).  
- Current observations and environment feedback always override this skill.