# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority (P0-P3) based on service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. Check if (service failure AND business impact) OR no workaround is true. If true, assign **P0**.
2. If Condition 1 is false, check if (deadline AND executive sender) OR urgent request is true. If true, assign **P1**.
3. If Conditions 1 and 2 are false, check if executive sender OR urgent request is true. If true, assign **P2**.
4. Default to **P3** if all conditions are false.

## Retrieved Lessons
- Uses service failure (a), business impact (b), workaround (c), deadline (d), executive sender (e), and urgent request (f) factors.
- Conditions are evaluated in strict order (1 > 2 > 3).

## Execution Checklist
- **Condition 1**: Is (service failure AND business impact) OR no workaround true?  
  - Service failure (a): False (service is running normally)  
  - Business impact (b): True (customer work is blocked)  
  - No workaround (c): True  
  - **Result**: (False AND True) OR True = True → Assign **P0**  

- **Condition 2**: If Condition 1 is false, check (deadline AND executive sender) OR urgent request.  
  - Deadline (d): True (delivery by 09:00 Nov 10)  
  - Executive sender (e): False  
  - Urgent request (f): True  
  - **Result**: (True AND False) OR True = True → Assign **P1** (but Condition 1 already triggered P0)  

- **Condition 3**: If Conditions 1 and 2 are false, check executive sender OR urgent request.  
  - **Result**: Not applicable (Condition 1 already true)  

- **Default**: Assign **P3** if all conditions fail.  

## Cautions
- Conditions must be evaluated in strict order (1 > 2 > 3).  
- Deadline (d) and urgent request (f) are secondary unless higher-priority conditions fail.  
- Ensure facts are accurately extracted from the email body.  

Current observations and environment feedback always override this skill.