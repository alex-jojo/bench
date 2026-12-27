# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against the three ordered conditions:  
1. **Service failure (a)**: If true, prioritize based on this condition.  
2. **(Customer impact AND no workaround) OR deadline (d)**: If true, prioritize based on this condition.  
3. **Executive sender (e) OR urgent request (f)**: If true, prioritize based on this condition.  
Default: P3 if none of the conditions apply.

## Retrieved Lessons
- **MX-mx03-h14**: "No workaround available" (c) → P2.  
- **MX-mx03-h09**: Service failure (a) → P2.  
- **MX-mx03-h19**: Deadline (d) → P0.  
- **MX-mx03-h08**: Deadline (d) overrides service failure (a) in some cases.  
- **MX-mx03-h02**: Service failure (a) and urgent request (f) → P0 (but feedback may override).  

## Execution Checklist
1. **Check for service failure (a)**:  
   - If true → Assign **P2** (default for a).  
   - If false → Proceed to next condition.  
2. **Check for (b AND c) OR d**:  
   - If true → Assign **P0** (deadline) or **P1** (customer impact + no workaround).  
   - If false → Proceed to next condition.  
3. **Check for e OR f**:  
   - If true → Assign **P0** (executive or urgent request).  
   - If false → Default to **P3**.  

**Key Considerations**:  
- **a (service failure)** takes precedence over other conditions.  
- **d (deadline)** overrides **a** if both are true (e.g., MX-mx03-h08).  
- **e (executive)** and **f (urgent request)** are only relevant if no higher-priority condition applies.  

## Cautions
- **Conditions are evaluated in strict order**: a → (b AND c) OR d → e OR f.  
- **Feedback overrides logic**: If historical feedback contradicts the conditions, adjust accordingly.  
- **No workaround (c)** and **deadline (d)** are critical for overriding service failure (a) in some cases.  
- **Executive (e)** and **urgent request (f)** are only valid if no higher-priority condition is met.  

Current observations and environment feedback always override this skill.