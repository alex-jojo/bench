# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority based on service failure, deadline, and executive sender status, applying conditions in order.

## Possible Strategies
Evaluate conditions in sequence: service failure (a), deadline (d), and executive sender (e). The first true condition determines priority. Default is P3 if none apply.

## Retrieved Lessons
- **MX-mx04-h01**: Executive status (e) overrides other conditions when true.
- **MX-mx04-h05**: Service failure (a) and deadline (d) are critical for priority determination.
- **MX-mx04-h10**: Service failure (a) maps to P0, executive status (e) maps to P1.

## Execution Checklist
1. **Check service failure (a)**: The email reports a service failure (a is true).  
   - **Priority: P0** (service failure is the first true condition).  
2. **Check deadline (d)**: The email states a deadline (d is true).  
   - **Already determined by a, so skip.**  
3. **Check executive sender (e)**: The sender is an executive (e is true).  
   - **Already determined by a, so skip.**  
4. **Default (P3)**: Only if none of the conditions (a, d, e) are true.  

## Cautions
- Conditions are evaluated in strict order: a → d → e.  
- Service failure (a) takes precedence over deadlines (d) and executive status (e).  
- Executive status (e) only overrides other conditions if no critical conditions (a, d) are true.  
- Default to P3 if no critical conditions apply.  

Current observations and environment feedback always override this skill.