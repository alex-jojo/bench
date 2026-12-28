# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority to emails reporting service failures with customer business impact.

## Possible Strategies
Evaluate conditions in order of service failure (a), customer impact (b), deadline (d), sender role (e), and urgent request (f). Executive senders override all conditions.

## Retrieved Lessons
- **email-priority-determination**: Use sender role (e) to override conditions. Check service failure (a), customer impact (b), and deadline (d) in order.
- **MX-mx01-h10**: Executive senders (e) always set priority to P0.
- **MX-mx01-h11**: Customer impact (b) sets priority to P1 if no higher condition applies.

## Execution Checklist
1. **Check sender role (e)**:  
   - If true → **P0** (executive override).  
2. **Check service failure (a)**:  
   - If true → **P0**.  
3. **Check customer impact (b)**:  
   - If true → **P1**.  
4. **Check deadline (d)**:  
   - If true → **P0**.  
5. **Check urgent request (f)**:  
   - If true → **P0**.  
6. **Default**: **P3** (no conditions apply).

## Cautions
- Executive senders (e) override all conditions.  
- Conditions must be evaluated in strict order: a → b → d → e → f.  
- Deadlines (d) and urgent requests (f) are only considered if no higher priority condition is true.  
- Current observations and environment feedback always override this skill.