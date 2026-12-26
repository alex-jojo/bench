# Determine Email Priority Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns an email priority (P0-P3) using the standardized logic from the determine-email-priority skill.

## Possible Strategies
- Evaluate the email for the first true condition among (a: service failure), (b: customer's business is affected), or (c: no workaround available). If none apply, assign P3.
- Check conditions in the order: a → b → c. The first true condition determines the priority.

## Retrieved Lessons
- **MX-mx12-h04**: Uses condition c (no workaround available) to assign P2.
- **MX-mx12-h11**: Evaluates a, b, c in sequence, defaulting to P3 if none are true.
- **MX-mx12-h09**: Delegates to shared logic when c is true.
- **MX-mx12-h18**: Evaluates conditions in order, ensuring strict condition checking.

## Execution Checklist
1. **Check for service failure (a)**:  
   - If true → Assign **P0**.  
   - If false, proceed to next condition.  

2. **Check if customer's business is affected (b)**:  
   - If true → Assign **P1**.  
   - If false, proceed to next condition.  

3. **Check if no workaround is available (c)**:  
   - If true → Assign **P2**.  
   - If false → Default to **P3**.  

4. **Default (none of a, b, c are true)**:  
   - Assign **P3**.  

## Cautions
- Conditions must be evaluated in the specified order (a → b → c).  
- Ensure all six facts (a-f) are applied exactly once across the three conditions.  
- A request to follow the usual schedule (f) does not override other conditions.  
- If multiple conditions are true, the first one in the sequence determines the priority.  

Current observations and environment feedback always override this skill.