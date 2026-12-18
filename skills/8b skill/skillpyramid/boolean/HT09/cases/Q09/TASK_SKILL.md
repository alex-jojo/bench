# Hotel Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition in the evaluation sequence (a → b → c) or the default logic.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 (condition `a`). If true, select **Yunbo Hotel**.
2. If `a` is false, verify if the lead guest arrived via train (condition `b`). If true, select **Qinglan Hotel**.
3. If `b` is false, confirm if the booking covers three consecutive nights (condition `c`). If true, select **Yunbo Hotel**.
4. If all conditions are false, use the default logic (e.g., Songting Hotel if arrival ≥ 22:00 and group size ≥ 2).

## Retrieved Lessons
- **Condition `a` (meeting time):** Select **Yunbo Hotel** if the first meeting starts before 09:00 (e.g., 08:59).  
- **Condition `b` (train arrival):** Select **Qinglan Hotel** if the lead guest arrives via train.  
- **Condition `c` (three nights):** Select **Yunbo Hotel** if the booking covers three consecutive nights.  

## Execution Checklist
1. **Check condition `a`:** Is the first meeting strictly before 09:00?  
   - Yes → Select **Yunbo Hotel**.  
   - No → Proceed to condition `b`.  
2. **Check condition `b`:** Did the lead guest arrive via train?  
   - Yes → Select **Qinglan Hotel**.  
   - No → Proceed to condition `c`.  
3. **Check condition `c`:** Is the booking for three consecutive nights?  
   - Yes → Select **Yunbo Hotel**.  
   - No → Use default logic (e.g., Songting Hotel if arrival ≥ 22:00 and group size ≥ 2).  

## Cautions
- Conditions must be evaluated in strict order: `a` → `b` → `c`.  
- Avoid assuming unmentioned facts (e.g., group size or arrival time cutoffs).  
- If all conditions fail, default to Songting Hotel only if arrival ≥ 22:00 and group size ≥ 2.  

Current observations and environment feedback always override this skill.