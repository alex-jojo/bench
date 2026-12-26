# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition in the evaluation sequence (a → b → c). If all conditions are false, use the default hotel.

## Possible Strategies
1. **Check condition a (meeting before 09:00)**: The first meeting starts at 08:30, which is strictly before 09:00. This makes condition **a true**.
2. **Verify condition b (train arrival)**: The lead guest arrives by high-speed train, making **condition b true**.
3. **Confirm condition c (three consecutive nights)**: The stay spans three consecutive nights, so **condition c is true**.
4. **Default option**: If all conditions fail, use the default hotel (Hechuan Hotel).

## Retrieved Lessons
- **Condition a prioritization**: When condition `a` is true, hotels like **Songting Hotel** or **Yunbo Hotel** are prioritized (based on historical feedback).
- **Condition b differentiation**: Train arrivals (like the high-speed train in this case) trigger **Hechuan Hotel** as the primary choice.
- **Condition c validation**: Three consecutive nights exclude **Qinglan Hotel** due to historical feedback.

## Execution Checklist
1. **Evaluate condition a first**:  
   - The meeting starts at **08:30**, which is strictly before **09:00** → **Condition a is true**.  
   - Use the hotel associated with condition `a` (e.g., **Songting Hotel** or **Yunbo Hotel**).  
2. **Check condition b (train arrival)**:  
   - The lead guest arrives by **high-speed train** → **Condition b is true**.  
   - If condition `a` is not the first true condition, select **Hechuan Hotel**.  
3. **Confirm condition c (three consecutive nights)**:  
   - The stay spans **three consecutive nights** → **Condition c is true**.  
   - Exclude **Qinglan Hotel** based on historical feedback.  
4. **Default option**:  
   - If all conditions fail, use the default hotel (**Hechuan Hotel**).

## Cautions
- **Condition a takes precedence**: Even if other conditions (e.g., `b` or `c`) are true, condition `a` is evaluated first.  
- **Arrival time (19:30)**: This affects condition `d` (arrival after 22:00), but it is only checked if prior conditions fail.  
- **Train arrival (high-speed)**: Triggers condition `b` logic, which may override condition `a` if `a` is not the first true condition.  
- **Exclude Qinglan Hotel**: When condition `c` is true, **Qinglan Hotel** is excluded based on historical feedback.  

Current observations and environment feedback always override this skill.