# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failures, customer impact, workarounds, deadlines, sender role, and explicit urgency.

## Possible Strategies
1. Evaluate conditions in strict order: a (service failure) → b (customer impact) → c (no workaround) → d (deadline) → e (executive sender) → f (urgent request).
2. If a condition is true, assign the corresponding priority (P0 for a, P1 for b, P2 for c).
3. If none of a-c are true, check d/e/f for overrides. If d or e is true, assign P0. If f is true, assign P0 if a-c are false.

## Retrieved Lessons
- **MX-mx07-h08**: Prioritize P0 if deadline (d) or executive (e) is true, even if a-c are false.
- **MX-mx07-h05**: P1 if customer's business is affected (b).
- **MX-mx07-h11**: P2 if no workaround (c) and deadline (d) are true.
- **MX-mx07-h20**: P0 if service failure (a) is true, overriding other factors.

## Execution Checklist
1. **Check a (service failure)**: Is the internal service failing?  
   - True → Assign **P0**.
2. **Else check b (customer impact)**: Is the customer's business affected?  
   - True → Assign **P1**.
3. **Else check c (no workaround)**: Is there no workaround available?  
   - True → Assign **P2**.
4. **Else check d (deadline)**: Is there a stated deadline?  
   - True → Assign **P0**.
5. **Else check e (executive sender)**: Is the sender an executive?  
   - True → Assign **P0**.
6. **Else check f (urgent request)**: Is there an explicit urgent request?  
   - True → Assign **P0**.
7. **Default**: Assign **P3** if all conditions are false.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- Deadline (d) and executive (e) override a-c if true.  
- Explicit urgency (f) only overrides if a-c are false.  
- Always prioritize the first true condition in the ordered list.  
- Current observations and environment feedback always override this skill.