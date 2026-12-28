# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel mode, check-in time, and meeting schedule, following the prioritized condition evaluation rules.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00), b (train arrival), c (3+ nights), d (arrival after 22:00), e (first visit), f (multiple travelers).
2. Use the first true condition or default if all are false.
3. Prioritize train arrival (b) when applicable, but follow strict condition order.

## Retrieved Lessons
- **select-hechuan-on-train-arrival**: Apply when condition b (train arrival) is true.
- **HT-ht09-h19**: Use when condition c (3+ nights) is true and b is false.
- **YunboHotelSelector**: Use when condition a (meeting before 09:00) is true.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - Task: Meeting at 08:59 → **True**.  
   - Select **Yunbo Hotel** (per YunboHotelSelector).  
2. **Check condition b**: Lead guest arrives by train.  
   - Task: Conventional passenger train → **True**.  
   - However, condition a is already true, so **do not override**.  
3. **Check condition c**: Booking covers 3+ nights.  
   - Task: 3 consecutive nights → **True**.  
   - Not applicable since condition a is already true.  
4. **Check condition d**: Arrival at or after 22:00.  
   - Task: 21:59 → **False**.  
5. **Check condition e**: First visit to city.  
   - Task: Lead guest has visited before → **False**.  
6. **Check condition f**: At least two travelers.  
   - Task: 2 travelers → **True**.  
   - Not applicable since condition a is already true.

## Cautions
- **Condition order matters**: Always evaluate a → b → c → d → e → f in sequence.  
- **Train arrival (b) takes precedence only if earlier conditions are false**.  
- **Meeting time (a) overrides train arrival (b) if both are true**.  
- **Default hotel**: Use "Qinglan Hotel" if all conditions are false.  

Current observations and environment feedback always override this skill.