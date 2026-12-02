# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the priority of conditions related to arrival time, transportation mode, and meeting schedule.

## Possible Strategies
Evaluate conditions in order (a, b, c, default). Use the first true condition. If all false, use the default. Conditions prioritize arrival time, transportation type, and meeting time.

## Retrieved Lessons
- HT-ht11-h09: When condition a (meeting before 09:00) is true, select **Yunbo Hotel**.
- HT-ht11-h15: When condition a is true, select **Hechuan Hotel** (conflict resolved by prioritizing a over other conditions).
- HT-ht11-h07: When condition b (train arrival) and d (arrival after 22:00) are true, select **Yunbo Hotel**.
- train-arrival-late-check-in: When condition b and d are true, select **Yunbo Hotel**.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - Meeting at 08:30 → **True**.  
   - Use HT-ht11-h09: Select **Yunbo Hotel**.  

2. **Verify other conditions**:  
   - **Condition b**: Train arrival → **True** (high-speed train).  
   - **Condition d**: Arrival at 23:00 → **True** (after 22:00).  
   - However, condition a is true and evaluated first, so it takes precedence.  

3. **Check condition f**: At least two travelers → **True** (2 travelers).  
   - Does not override condition a.  

4. **Final decision**:  
   - Since condition a is true, **Yunbo Hotel** is selected.  

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default).  
- Conflicting skills (e.g., HT-ht11-h09 vs. HT-ht11-h15) are resolved by prioritizing the first true condition.  
- Always verify arrival time and transportation mode against the itinerary.  

Current observations and environment feedback always override this skill.