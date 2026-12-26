# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate conditions in order: 
1. Check for explicit deadline (d) or urgent request (f) → P0
2. Check for executive sender (e) or business impact (b) → P1
3. Check for no workaround (c) → P2
Default to P3 if none apply

## Retrieved Lessons
- **MX-mx07-h13**: Prioritize P0 for deadlines (d) or urgent requests (f). P1 for executives (e) or business impact (b). P2 for no workaround (c). Default to P3.
- **MX-mx07-h19**: Executive sender (e) triggers P1 even without business impact (b).
- **MX-mx07-h10**: Business impact (b) triggers P1 when no deadline (d), executive (e), or urgent request (f) exists.

## Execution Checklist
1. **Check for deadline (d) or urgent request (f)**: 
   - Does the email mention a deadline? 
   - Does it explicitly request urgent/immediate action?
   - If yes → **Label: P0**
2. **Check for executive sender (e) or business impact (b)**: 
   - Is the sender an executive?
   - Is the customer's business affected?
   - If yes → **Label: P1**
3. **Check for no workaround (c)**: 
   - Is there no available workaround?
   - If yes → **Label: P2**
4. **Default**: If none of the above → **Label: P3**

## Cautions
- Conditions must be evaluated in strict order (d/f → e/b → c). 
- Default to P3 only if all three conditions are false.
- Verify "urgent" or "immediate" is explicitly stated for f.
- Ensure business impact (b) is clearly indicated (e.g., "customer work blocked").
- Confirm no workaround (c) is explicitly stated.

Current observations and environment feedback always override this skill.