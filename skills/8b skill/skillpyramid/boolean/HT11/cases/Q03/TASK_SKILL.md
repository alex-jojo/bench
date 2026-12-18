# Hotel Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a (early morning meeting), b (train arrival), and c (three-night stay) in sequence. The first true condition determines the hotel selection.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 (condition a). If true, select Yunbo Hotel.
2. If condition a is false, verify arrival via train (condition b). If true, select Hechuan Hotel.
3. If conditions a and b are false, confirm three consecutive nights (condition c). If true, select Qinglan Hotel.
4. If all conditions are false, use the default selection (Songting Hotel).

## Retrieved Lessons
- **HT-ht11-h05**: Selects "Songting Hotel" as the default for condition a (meeting before 09:00).  
- **HT-ht11-h09**: Selects "Yunbo Hotel" when condition a is the first true condition.  
- **HT-ht11-h12**: Enforces strict evaluation order (a → b → c) and prioritizes the first true condition.  
- **HT-ht11-h20**: Selects "Hechuan Hotel" if condition b (train arrival) is true and earlier conditions are false.  

## Execution Checklist
1. **Check condition a**:  
   - The first meeting starts at **08:20**, which is strictly before 09:00.  
   - **Condition a is true**.  
2. **Evaluate condition b**:  
   - The lead guest arrives by **car**, not train.  
   - **Condition b is false**.  
3. **Verify condition c**:  
   - The trip spans **2 consecutive nights**, not 3.  
   - **Condition c is false**.  
4. **Apply condition a rule**:  
   - Since condition a is the first true condition, select **Yunbo Hotel** (per HT-ht11-h09).  

## Cautions
- **Arrival by car** invalidates condition b.  
- **Two-night stay** invalidates condition c.  
- **Meeting time must be strictly before 09:00** (08:59 is valid, 09:00 is not).  
- Ensure no higher-priority conditions (a, b, c) are overlooked.  

Current observations and environment feedback always override this skill.