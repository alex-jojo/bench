# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.

## Possible Strategies
1. Check for service failure (a), customer impact (b), or no workaround (c) in order.  
2. If none of a, b, c are true, evaluate the default (d, e, f).  
3. Map the first true condition or default to the appropriate priority.

## Retrieved Lessons
- **MX-mx09-h11**: If a, b, c are true but the sender requests a non-urgent schedule (f), default to P3.  
- **MX-mx09-h14**: Service failure (a) directly maps to P0, overriding other conditions.  
- **MX-mx09-h16**: Customer impact (b) without a deadline (d) defaults to P3.

## Execution Checklist
1. **Check for service failure (a)**:  
   - "Internal processing service has failed" → **True**.  
   - **Priority: P0** (service failure takes precedence).  

2. **Check for customer impact (b)**:  
   - "Customer's work is blocked" → **True**, but a is already true.  

3. **Check for no workaround (c)**:  
   - "No workaround available" → **True**, but a is already true.  

4. **Check for deadline (d)**:  
   - "No deadline agreed" → **False**.  

5. **Check for executive sender (e)**:  
   - "Sender is Chief Operating Officer" → **True**, but a is already true.  

6. **Check for urgent request (f)**:  
   - "Follow usual schedule" → **False** (no explicit urgent action).  

**Final Priority**: **P0** (service failure is the first true condition).

## Cautions
- **Service failure (a)** always takes precedence over other conditions.  
- **Urgent request (f)** overrides deadlines (d) if explicitly stated.  
- **Default (P3)** applies only when a, b, c are false.  
- **Customer impact (b)** without a deadline (d) defaults to P3.  

Current observations and environment feedback always override this skill.