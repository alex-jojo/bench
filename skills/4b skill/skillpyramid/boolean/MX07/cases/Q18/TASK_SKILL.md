# Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
- Check for service failure (a) first, as it is the most urgent condition.
- If no service failure, check if customer business is affected (b).
- If workaround is unavailable (c), prioritize accordingly.
- If a deadline is stated (d), prioritize based on urgency.
- If sender is an executive (e), consider higher priority.
- If an explicit urgent request (f) is made, override other conditions.

## Retrieved Lessons
- **priority-determination**: Directly applies the condition-checking logic in sequence.
- **MX-mx07-h06**: Emphasizes strict order of evaluation (a → b → c → d → e → f).
- **MX-mx07-h05**: Reinforces that deadlines and executive status have priority over customer impact.
- **MX-mx07-h08**: Clarifies that urgent requests (f) override all conditions except service failure (a).
- **MX-mx07-h09**: Highlights that workaround availability (c) takes precedence over customer impact (b).

## Execution Checklist
1. **Check condition a (service failure reported):**  
   - True (technical team confirmed internal processing service failure).  
   - **Assign P0** (most urgent).

2. **If a is false, check condition b (customer business affected):**  
   - True (customer work is blocked).  
   - However, condition c (no workaround available) is false (workaround is available).  
   - Proceed to condition d (deadline stated):  
     - True (delivery must be completed by 09:00 on November 10).  
     - **Assign P0** (deadline overrides customer impact).

3. **If d is false, check condition e (sender is executive):**  
   - False (sender is a Project Specialist).  

4. **If e is false, check condition f (urgent request explicitly made):**  
   - False (sender requests to follow the usual schedule).  

5. **If none apply, default to P3.**

## Cautions
- **Conditions must be evaluated in strict sequence** (a → b → c → d → e → f).  
- **Deadline (d) and executive status (e) have priority over customer impact (b)**.  
- **Urgent request (f) overrides all conditions except service failure (a)**.  
- **Workaround availability (c) takes precedence over customer impact (b)**.  
- **Environment feedback always overrides the logic**.  

Current observations and environment feedback always override this skill.