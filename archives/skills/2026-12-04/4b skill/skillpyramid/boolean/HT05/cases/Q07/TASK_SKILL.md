# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival, meeting time, and trip details.

## Possible Strategies
Evaluate conditions a (meeting time), b (train arrival), and c (stay duration) in order. If none are met, use the default. Prioritize train arrivals (condition b) when applicable.

## Retrieved Lessons
- HT-ht05-h06: Prioritizes train arrival (condition b) over meeting time (condition a).
- HT-ht05-h18: Selects Hechuan Hotel for train arrivals (condition b) or meetings starting before 09:00 (condition a).
- HT-ht05-h08: Delegates train arrival logic to a specialized skill for consistent prioritization.

## Execution Checklist
1. **Check condition b (train arrival):**  
   - The lead guest's final intercity leg is a high-speed train (true).  
   - **Action:** Use Hechuan Hotel (condition b is true).  

2. **Verify other conditions (a, c, d, e, f):**  
   - Condition a (meeting before 09:00): True (08:30).  
   - Condition c (3+ nights): True.  
   - Condition d (arrival after 22:00): False (19:30).  
   - Condition e (first visit): True.  
   - Condition f (2+ travelers): True.  

3. **Apply priority rules:**  
   - Since condition b is true, Hechuan Hotel is selected regardless of other conditions.  

## Cautions
- Always evaluate conditions in strict order (a → b → c).  
- Train arrival (condition b) takes precedence over meeting time (condition a).  
- Environment feedback overrides all decisions.  
- Ensure the lead guest's final intercity leg is confirmed as a train (condition b) before applying this logic.  

Current observations and environment feedback always override this skill.