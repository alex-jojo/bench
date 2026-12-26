# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the email's priority (P0-P3) based on service failure, business impact, deadlines, urgency, and sender role.

## Possible Strategies
1. **Check for explicit urgency or deadlines** (f or d) first, as these trigger the highest priority (P0).
2. **Evaluate business impact or executive sender** (b or e) if urgency/deadline conditions are false, assigning P1.
3. **Assess workaround availability** (c) if no higher conditions are met, assigning P2.
4. **Default to P3** if none of the above conditions apply.

## Retrieved Lessons
- **MX-mx07-h20**: Explicit urgent requests (f) or deadlines (d) directly trigger **P0**, overriding other factors.
- **MX-mx07-h16**: Business impact (b) alone can trigger **P0** if urgency/deadline conditions are absent.
- **MX-mx07-h10**: Business impact (b) without urgency/deadline conditions defaults to **P1**.
- **MX-mx07-h13**: Deadlines (d) and urgency (f) are prioritized over business impact (b) or executive sender (e).

## Execution Checklist
1. **Identify urgency or deadline**:  
   - Does the email state "urgent" or "immediate action" (f)?  
   - Is there a stated deadline (d)?  
   → **If yes**, prioritize **P0**.

2. **Check business impact or executive sender**:  
   - Is the customer's work blocked (b)?  
   - Is the sender an executive (e)?  
   → **If yes**, prioritize **P1** (only if urgency/deadline conditions are false).

3. **Evaluate workaround availability**:  
   - Is no workaround available (c)?  
   → **If yes**, prioritize **P2** (only if no higher conditions are met).

4. **Default to P3**:  
   → **If none of the above apply**, assign **P3**.

## Cautions
- **Ambiguity in urgency**: Ensure "urgent" or "immediate" is explicitly stated (f) to avoid misclassification.  
- **Deadline precedence**: A stated deadline (d) alone may trigger **P0** even without explicit urgency.  
- **Executive sender**: While executives (e) influence priority, they are secondary to urgency/deadline conditions.  
- **Workaround availability**: A workaround (¬c) reduces urgency but does not override deadlines or explicit urgency.

Current observations and environment feedback always override this skill.