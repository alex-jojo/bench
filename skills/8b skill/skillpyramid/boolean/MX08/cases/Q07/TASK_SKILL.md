# Priority Evaluation Based on Ordered Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and urgency using ordered conditions.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) together, or no workaround (c)
2. Evaluate deadlines (d) if no higher-priority conditions are met
3. Check for executive sender (e) or urgent request (f) if no higher-priority conditions are met
4. Default to P3 if none of the conditions apply

## Retrieved Lessons
- **Condition 1**: (a AND b) OR c → P0 (service failure, customer impact, or no workaround)
- **Condition 2**: d → P1 (deadline)
- **Condition 3**: e OR f → P2 (executive sender or urgent request)
- **Default**: P3 (no conditions met)

## Execution Checklist
1. **Check Condition 1**: Is there a service failure (a) and customer impact (b)? OR is there no workaround (c)?  
   - If true → **Assign P0**
2. **Check Condition 2**: Is there a stated deadline (d)?  
   - If true → **Assign P1**
3. **Check Condition 3**: Is the sender an executive (e) OR is there an urgent request (f)?  
   - If true → **Assign P2**
4. **Default**: If all conditions are false → **Assign P3**

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Do not assume missing conditions; rely solely on explicit email content
- A deadline (d) alone does not override no workaround (c) unless service failure (a) is also present
- Urgent requests (f) take precedence over deadlines (d) if both are present

Current observations and environment feedback always override this skill.