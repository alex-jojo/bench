# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests.

## Possible Strategies
1. Check for service failure (a), customer impact (b), or no workaround (c) in order.  
2. If none of these are true, evaluate deadlines (d), executive status (e), or urgent requests (f).  
3. Use the first true condition to assign priority. If all are false, default to P2.

## Retrieved Lessons
- **Urgent requests (f)** override other factors.  
- **Deadlines (d)** and **executive status (e)** strongly influence priority.  
- **Customer impact (b)** is critical when true.  

## Execution Checklist
- **a**: Service failure? (False in this case)  
- **b**: Customer's business affected? (True)  
- **c**: No workaround available? (False)  
- **d**: Deadline stated? (True)  
- **e**: Sender is an executive? (True)  
- **f**: Explicit urgent request? (True)  

**First true condition**: **b** (customer's business is affected) → **P0**.  
**Additional factors**: Deadline (d) and urgent request (f) confirm **P0**.  

## Cautions
- Always evaluate conditions in order (a → b → c).  
- Urgent requests (f) and deadlines (d) override other factors if true.  
- If no conditions are met, default to **P2**.  

Current observations and environment feedback always override this skill.