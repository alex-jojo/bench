# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition from a predefined order of evaluation.

## Possible Strategies
1. Parse trip details to determine condition parameters (a, b, c, d, e, f)
2. Evaluate conditions in strict order: a → b → c → d → e → f
3. Map the first true condition to the corresponding hotel selection

## Retrieved Lessons
- When condition `d` (arrival after 22:00) is the first true condition, select **Qinglan Hotel**
- Conditions must be evaluated in order with no overrides
- The default selection is **Songting Hotel** only when all conditions are false

## Execution Checklist
1. **Check condition a**: Is the first meeting before 09:00?  
   - Observation: Meeting starts at 09:10 → **False**

2. **Check condition b**: Is the intercity leg a train?  
   - Observation: Arriving by car → **False**

3. **Check condition c**: Are three consecutive nights booked?  
   - Observation: Two consecutive nights → **False**

4. **Check condition d**: Is arrival time ≥22:00 on check-in date?  
   - Observation: Arrival at 23:10 → **True**  
   - **Select Qinglan Hotel**

5. **Check condition e**: Is this the lead guest's first visit?  
   - Observation: Has visited before → **False**

6. **Check condition f**: Are there ≥2 travelers?  
   - Observation: Traveling alone → **False**

## Cautions
- Strictly follow the evaluation order (a → b → c → d → e → f)
- Verify arrival times against the 22:00 cutoff for condition d
- The default selection (Songting Hotel) only applies when all conditions are false

Current observations and environment feedback always override this skill.