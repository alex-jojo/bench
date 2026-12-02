# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel for a business trip based on the company's travel policy, evaluating conditions in order and applying the first true condition.

## Possible Strategies
Evaluate the three conditions in order: a (meeting time), b (arrival method), and d (arrival time). If none are true, apply the default based on remaining facts (c, e, f).

## Retrieved Lessons
- **HT-ht05-h08**: Prioritizes train arrivals (condition b) through a dedicated skill.
- **train-arrival-hechuan**: Selects Hechuan Hotel specifically for train arrivals.
- **HT-ht05-h05**: Delegates train arrival logic to the train-arrival-hechuan skill.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - True (08:59 is true).  
   - **If true**, proceed to condition a's logic.  
2. **Check condition b**: Lead guest's final intercity leg is a train (true).  
   - True (conventional passenger train).  
   - **If true**, delegate to `train-arrival-hechuan` skill.  
3. **Check condition d**: Hotel arrival is at or after 22:00 on check-in date.  
   - False (arrival at 21:59).  
   - **If true**, apply logic for arrival after 22:00.  
4. **Default**: Apply rules based on c (3 nights), e (first visit), and f (multiple travelers).  

## Cautions
- **Condition order matters**: Evaluate a first, then b, then d.  
- **Train arrivals (b = true)** override other conditions when applicable.  
- **Verify timing cutoffs**: Ensure arrival time meets 22:00 cutoff for condition d.  
- **Use default only when all three conditions are false**.  

Current observations and environment feedback always override this skill.