# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's travel conditions, prioritizing the first true condition (a, b, c, d, e, f) or the default when all are false.

## Possible Strategies
1. Evaluate conditions in strict order: a → b → c → d → e → f.  
2. If the lead guest arrives by train (b = true), delegate to the train-arrival-hotel-selection skill.  
3. For other conditions, apply logic from HT-ht03-h16 (Hechuan for 3-night stays + first visit) if applicable.  

## Retrieved Lessons
- **Train-arrival-hotel-selection**: Selects Hechuan Hotel when the lead guest's final intercity leg is a train.  
- **HT-ht03-h16**: Selects Hechuan Hotel when c (3 nights) and e (first visit) are true, but only if b (train) is false.  

## Execution Checklist
1. **Check condition b**:  
   - Lead guest arrives by conventional passenger train → **b = true**.  
   - Delegate to `train-arrival-hotel-selection` → Output **Hechuan Hotel**.  
2. **If b = false**:  
   - Check condition a: Meeting starts at 09:00 → **a = false**.  
   - Check condition c: 3 consecutive nights → **c = true**.  
   - Check condition d: Arrival at 22:00 → **d = true**.  
   - Check condition e: First visit → **e = true**.  
   - Check condition f: 2 travelers → **f = true**.  
   - Use HT-ht03-h16: c and e are true, and b is false → Output **Hechuan Hotel**.  

## Cautions
- Conditions are evaluated in strict order. Train arrivals (b = true) override other criteria.  
- Ensure all six facts are uniquely applied across conditions.  
- If the environment feedback contradicts the skill, prioritize the feedback.  
- The default (**Qinglan Hotel**) is only used if all conditions are false.