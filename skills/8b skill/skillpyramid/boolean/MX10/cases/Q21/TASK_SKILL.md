# Email Priority Assignment Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority levels (P0-P3) to emails based on service failure, customer impact, deadlines, and sender role using organizational policy conditions.

## Possible Strategies
Evaluate the six conditions in strict order: 
1. **Service failure (a)**: If true, assign P0.
2. **Customer business affected (b)**: If true, assign P1.
3. **No workaround (c)**: If true, assign P2.
4. **Deadline (d)**: If true, assign P1.
5. **Executive sender (e)**: If true, assign P2.
6. **Urgent request (f)**: If true, assign P2.
Default to **P3** if all conditions are false.

## Retrieved Lessons
- **condition-evaluation-for-priority-assignment**: Evaluates conditions in strict order (a → b → c → d → e → f) with P0-P3 mapping.
- **mx-mx10-h11**: Prioritizes P0 when both service failure (a) and customer impact (b) are confirmed.
- **mx-mx10-h03**: Assigns P2 when customer business is blocked (b) or no workaround exists (c).
- **mx-mx10-h01**: Defaults to P3 when service failure (a), customer impact (b), and workaround (c) are all false.
- **mx-mx10-h13**: Assigns P1 for service failure (a) with customer impact (b) and available workaround (c is false).
- **mx-mx10-h02**: Uses deadline (d) or executive sender (e) to assign P2.

## Execution Checklist
1. **Check service failure (a)**: Is the email reporting a service failure?  
   - If **yes**, assign **P0** and stop evaluation.  
   - If **no**, proceed to next condition.  

2. **Check customer business impact (b)**: Is the customer's work blocked or business affected?  
   - If **yes**, assign **P1** and stop evaluation.  
   - If **no**, proceed to next condition.  

3. **Check workaround availability (c)**: Is a workaround available?  
   - If **no**, assign **P2** and stop evaluation.  
   - If **yes**, proceed to next condition.  

4. **Check for deadline (d)**: Is a deadline explicitly stated?  
   - If **yes**, assign **P1** and stop evaluation.  
   - If **no**, proceed to next condition.  

5. **Check sender role (e)**: Is the sender an executive?  
   - If **yes**, assign **P2** and stop evaluation.  
   - If **no**, proceed to next condition.  

6. **Check for urgent request (f)**: Is urgent or immediate action explicitly requested?  
   - If **yes**, assign **P2** and stop evaluation.  
   - If **no**, proceed to default.  

7. **Default (P3)**: If all conditions are false, assign **P3**.

## Cautions
- **Strict evaluation order**: Conditions must be evaluated in sequence (a → b → c → d → e → f). Later conditions (e.g., e or f) do not override earlier true conditions.  
- **Deadline vs. urgency**: A stated deadline (d) or executive sender (e) only affects priority if earlier conditions (a, b, c) are false.  
- **Executive override**: Executive sender (e) does not override service failure (a) or customer impact (b).  
- **Urgent requests**: A request to follow the usual schedule explicitly negates urgent action (f).  
- **Workaround availability**: A workaround (c) reduces urgency but does not eliminate it if customer business is blocked (b).  

Current observations and environment feedback always override this skill.