# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a, b, c, d, e, f in order and applying the first true condition's mapping. If all conditions are false, use the default hotel.

## Possible Strategies
1. **Check Condition a**: If the first meeting is before 09:00, select Hechuan Hotel (HT-ht05-h11).  
2. **Check Condition b**: If the lead guest arrives via train, evaluate further conditions (HT-ht05-h16, HT-ht05-h12).  
3. **Check Condition c**: If the booking covers at least three consecutive nights, prioritize this over lower-priority conditions.  
4. **Check Condition d**: If arrival is at or after 22:00, evaluate alongside train arrival (HT-ht05-h07).  
5. **Check Condition e**: If it's the lead guest's first visit, select the default hotel (Qinglan Hotel).  
6. **Check Condition f**: If at least two people are on the trip, use the default hotel.  

## Retrieved Lessons
- **HT-ht05-h11**: Selects Hechuan Hotel when condition **a** (meeting before 09:00) is true.  
- **HT-ht05-h16**: Selects Yunbo Hotel when condition **b** (train arrival) is true and no higher-priority condition is met.  
- **HT-ht05-h07**: Selects Yunbo Hotel when **b** and **d** (arrival after 22:00) are both true.  
- **condition-evaluation-process**: Conditions must be evaluated in strict order (a → b → c → d → e → f).  

## Execution Checklist
1. **Check Condition a**: The first meeting starts at 08:20 (before 09:00) → **Condition a is true**.  
2. **Apply Mapping for a**: Select **Hechuan Hotel** (HT-ht05-h11) as the first true condition.  
3. **Verify Other Conditions**: Conditions b, d, and f are also true, but **a takes priority** due to evaluation order.  
4. **Final Decision**: Use **Hechuan Hotel** as the contract hotel.  

## Cautions
- **Condition a overrides all others**: Even if multiple conditions (e.g., b, d) are true, **a** takes precedence.  
- **Default Hotel**: Only use Qinglan Hotel if all conditions (a–f) are false.  
- **Ambiguity**: If conditions conflict, recheck the trip details to confirm priority order.  

Current observations and environment feedback always override this skill.