# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the priority evaluation of conditions a → b → c, with fallback to default options if all conditions are false.

## Possible Strategies
1. Evaluate conditions in priority order: a (meeting before 09:00) → b (train intercity leg) → c (three consecutive nights).
2. Use condition-priority-enforcement to determine the first true condition.
3. Map the first true condition to the corresponding hotel:
   - **Condition a (true)**: Select Songting Hotel.
   - **Condition b (true)**: Select Songting Hotel (per HT-ht12-h15).
   - **Condition c (true)**: Select Songting Hotel (per HT-ht12-h19).
4. If all conditions are false, use the default hotel selection.

## Retrieved Lessons
- **HT-ht12-h20**: Condition a (meeting before 09:00) directly maps to Songting Hotel.
- **HT-ht12-h15**: Train intercity leg (condition b) also maps to Songting Hotel.
- **HT-ht12-h19**: Three consecutive nights (condition c) maps to Songting Hotel.
- **HT-ht12-h17**: Excludes Songting Hotel when condition a is true, but this conflicts with HT-ht12-h20. Prioritize HT-ht12-h20 as it explicitly states selection for condition a.

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:20 (before 09:00) → **True**.
2. **Check condition b**: Arrival by intercity train → **True**.
3. **Check condition c**: 2 consecutive nights (not 3) → **False**.
4. **Evaluate priority**: Condition a is the first true condition.
5. **Select hotel**: Apply HT-ht12-h20 → **Songting Hotel**.

## Cautions
- Ensure strict priority order: a > b > c.
- Verify arrival time cutoffs for condition d (23:10 > 22:00 → True, but irrelevant if a is true).
- Conflicts between HT-ht12-h17 and HT-ht12-h20 are resolved by prioritizing HT-ht12-h20 for condition a.

Current observations and environment feedback always override this skill.