# Hotel Selection Hierarchical Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel (Songting, Yunbo, Hechuan, Qinglan) based on hierarchical condition evaluation derived from trip details (arrival time, transport mode, meeting time, visit status, travelers).

## Possible Strategies
Evaluate trip facts against ordered conditions (a-f), apply the first true condition, and map to hotel options using predefined mappings. Use default if all conditions are false.

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions must be evaluated in strict order (a > b > c > d > e > f). 
- **HT-ht05-h07**: If e (first visit) and d (arrival after 22:00) are true, select Hechuan Hotel. 
- **HT-ht05-h16**: If b (train) and d (arrival after 22:00) are true, select Yunbo Hotel. 
- **HT-ht05-h18**: If a (early meeting) and e (first visit) are true, select Yunbo Hotel. 
- **HT-ht05-h20**: Default hotel may vary (e.g., Qinglan) when conditions are unmet.

## Execution Checklist
1. **Parse Trip Facts**:
   - Arrival time: 20:40 on check-in date (d = false).
   - Transport: High-speed train (b = true).
   - Meeting time: 14:00 next day (a = false).
   - First visit: e = true.
   - Travelers: 3 (f = true).
   - Stay duration: 1 night (c = false).

2. **Evaluate Conditions in Order**:
   - **Condition a**: False (meeting after 09:00).
   - **Condition b**: True (train arrival), but requires d (arrival after 22:00) to be true for Yunbo Hotel (HT-ht05-h16). Since d is false, this condition fails.
   - **Condition e AND NOT c**: True (first visit + <3 nights). Maps to Hechuan Hotel (HT-ht05-h07).

3. **Select Hotel**:
   - First true condition: e AND NOT c → Hechuan Hotel.

4. **Default Handling**:
   - If all conditions false, default is Songting Hotel (per HT-ht05-h07).

## Cautions
- Conditions must be evaluated strictly in order (a > b > c > d > e > f).
- Transport mode classification (train vs. car/bus) is critical for condition b.
- Default hotel may vary depending on instance (Songting vs. Qinglan), but current evidence supports Songting as default unless specific conditions apply.
- Ensure arrival time comparisons (e.g., d = arrival after 22:00) are correctly interpreted.

Current observations and environment feedback always override this skill.