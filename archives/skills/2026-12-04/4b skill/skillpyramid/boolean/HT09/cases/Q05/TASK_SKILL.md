# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a-f) in priority order, considering the lead guest's travel method, arrival timing, and trip details.

## Possible Strategies
1. Evaluate conditions a-f in strict sequence: a → b → c → d → e → f.
2. Use condition-specific rules for each true condition (e.g., condition a selects Songting Hotel, condition b selects Hechuan Hotel, etc.).
3. Prioritize the first true condition, even if other conditions are also true.

## Retrieved Lessons
- **HT-ht09-h01**: Train arrival (condition b) triggers Hechuan Hotel selection.
- **HT-ht09-h11**: Early meeting (condition a) triggers Songting Hotel selection.
- **HT-ht09-h17**: Condition evaluation prioritizes a-f in order, with defaults for no matches.
- **HT-ht09-h08**: Delegates to condition-evaluation logic for priority checks.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - If true → Select **Songting Hotel** (from HT-ht09-h11).
2. **Check condition b**: Lead guest arrives by train.  
   - If true → Select **Hechuan Hotel** (from HT-ht09-h09).
3. **Check condition c**: Booking covers ≥3 nights.  
   - If true → Select **Hechuan Hotel** (from HT-ht09-h17).
4. **Check condition d**: Hotel arrival ≥22:00.  
   - If true → Select **Qinglan Hotel** (from HT-ht09-h17).
5. **Check condition e**: First visit to the city.  
   - If true → Select **Yunbo Hotel** (from HT-ht09-h11).
6. **Check condition f**: At least two travelers.  
   - If true → Select **Yunbo Hotel** (from HT-ht09-h11).
7. **Default**: If no conditions are true → Select **Qinglan Hotel**.

## Cautions
- **Order matters**: Always check conditions in sequence (a → b → c → d → e → f).  
- **Conflict resolution**: If multiple conditions are true, the first one in the sequence takes precedence.  
- **Arrival timing**: Condition d is only true if the hotel arrival is at or after 22:00.  
- **Train arrival**: Condition b is true for trains (not buses, flights, or cars).  
- **First visit**: Condition e is false if the lead guest has visited before.  

Current observations and environment feedback always override this skill.