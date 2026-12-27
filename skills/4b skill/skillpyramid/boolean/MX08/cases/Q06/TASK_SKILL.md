# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests.

## Possible Strategies
Evaluate conditions in strict order: first check for service failure (a) or deadline (d), then customer impact (b) or executive sender (e), then no workaround (c) or urgent request (f). Assign priority based on first true condition.

## Retrieved Lessons
- Prioritize service failures (a) over other factors
- Deadlines (d) and executive status (e) are not prioritized over service failures (a)
- Urgent requests (f) override only if explicitly stated
- Default to P3 if none of the conditions apply

## Execution Checklist
1. Check if service failure (a) is reported:  
   - This email reports "internal processing service has failed" → **a = true**  
   → Assign **P0** (immediate action required)  

2. If a is false, check for customer impact (b):  
   - Customer confirms work is "proceeding normally" → **b = false**  

3. If b is false, check for deadline (d):  
   - No agreed delivery date → **d = false**  

4. If d is false, check for executive sender (e):  
   - Sender is "Project Specialist" → **e = false**  

5. If e is false, check for urgent request (f):  
   - Request to "follow up on usual schedule" → **f = false**  

6. If all conditions false, assign default **P3**  

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)  
- Service failures (a) override other factors even if no workaround (c) is present  
- Deadlines (d) and executive status (e) are only relevant if service failure (a) is not present  
- Always verify that all six facts (a-f) are evaluated exactly once across the three conditions  
- Current observations and environment feedback always override this skill