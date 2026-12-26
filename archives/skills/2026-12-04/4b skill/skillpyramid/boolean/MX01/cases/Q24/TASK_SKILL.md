# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency, following a strict condition hierarchy.

## Possible Strategies
1. Evaluate conditions in order: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f). 
2. Assign priority based on first true condition: P0 for a/d/e/f, P1 for b, P2 for c, P3 as default.
3. Use organizational policy to validate final priority.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Prioritizes service failure (a) as the highest condition. Deadlines (d) and urgent requests (f) override lower-priority conditions if true. Executive senders (e) trigger P0.
- **Condition order**: a → b → c → d → e → f. Default (P3) applies only when all conditions are false.

## Execution Checklist
1. **Check a (Service failure)**: Is the email reporting a service failure?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
2. **Check b (Customer's business affected)**: Is the customer's work blocked?  
   - Yes → Assign **P1**.  
   - No → Proceed to next condition.  
3. **Check c (No workaround available)**: Is there no workaround for the issue?  
   - Yes → Assign **P2**.  
   - No → Proceed to next condition.  
4. **Check d (Deadline)**: Is there a stated deadline?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
5. **Check e (Executive sender)**: Is the sender an executive?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
6. **Check f (Urgent request)**: Does the sender explicitly ask for immediate action?  
   - Yes → Assign **P0**.  
   - No → Default to **P3**.  

## Cautions
- **Condition order is critical**: a → b → c → d → e → f. Later conditions (e/f) only override if earlier conditions are false.  
- **Default (P3)**: Only applies when all six facts (a-f) are false.  
- **Conflicting conditions**: Deadlines (d) and urgent requests (f) override lower-priority conditions if true.  
- **Executive senders (e)**: Always trigger P0 regardless of other factors.  
- **Customer impact (b)**: Only applies if the customer's work is blocked.  
- **Workaround (c)**: Only applies if no workaround is available.  

Current observations and environment feedback always override this skill.