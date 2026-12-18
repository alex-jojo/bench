# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and urgency conditions.

## Possible Strategies
Evaluate conditions in order: 
1. Check if service failure (a) or business impact (b) exists
2. Verify if no workaround (c) and deadline (d) are present
3. Confirm executive sender (e) or urgent request (f)
If all conditions are false, default to P3.

## Retrieved Lessons
- When all service failure (a), business impact (b), and no workaround (c) are false, default to **P3** (MX-mx04-h04).
- Deadline (d) and workaround (c) combinations trigger **P0** (MX-mx04-h16).
- Executive sender (e) or urgent request (f) trigger **P1** or **P2** when earlier conditions are false.

## Execution Checklist
1. **Check service failure (a)**: Is the service reported as failed?  
   - Email states: "internal processing service is running normally" → **False**
2. **Check business impact (b) or no workaround (c) with deadline (d)**:  
   - Customer unaffected (b = False), workaround available (c = False), no deadline (d = False) → **False**
3. **Check executive sender (e) or urgent request (f)**:  
   - Sender is Project Specialist (e = False), request to follow usual schedule (f = False) → **False**
4. **Default to P3**: All conditions false → **P3**

## Cautions
- Prioritize exact condition matching over assumptions.
- Default to P3 when no conditions apply.
- Ensure no missing information from email content.

Current observations and environment feedback always override this skill.