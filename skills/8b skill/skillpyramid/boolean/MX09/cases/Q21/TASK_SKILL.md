# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, executive sender, deadlines, customer impact, and urgent requests using organizational policy.

## Possible Strategies
1. Check if sender is executive (e) or reports service failure (a) → P0
2. If no P0 trigger, check for stated deadline (d) → P2
3. If no deadline, check if customer business is affected (b) and no workaround (c) → P1
4. If none of the above, default to P3

## Retrieved Lessons
- **executive-or-service-failure-p0**: P0 for executives (e) or service failures (a)
- **mx09-h17-deadline-priority**: P2 for deadlines (d) unless overridden by e/a
- **check-executive-or-service-failure**: Verify executive status (e) or service failure (a)
- **mx-mx09-h16**: Executive/service failure (e/a) takes precedence over all other conditions

## Execution Checklist
1. **Check sender role**: 
   - Is sender an executive? (Yue Lin is Chief Operating Officer → **true**)
   - If yes → Assign **P0** immediately

2. **Verify service status**: 
   - Does email report service failure? 
   - "Internal processing service is running normally" → **false**

3. **Check for deadlines**: 
   - Is there a stated deadline? 
   - "We have not agreed on a delivery date" → **false**

4. **Assess customer impact**: 
   - Is customer business affected? 
   - "Customer has confirmed their work is blocked" → **true**
   - Is workaround available? 
   - "We have verified that a workaround is available" → **false**

5. **Check for urgent requests**: 
   - Does sender ask for urgent action? 
   - "Please follow up on the usual schedule" → **false**

6. **Default priority**: 
   - If no conditions apply → Assign **P3**

## Cautions
- Executive status (e) overrides all other conditions
- Service failure (a) takes precedence over deadlines (d) and urgent requests (f)
- Ensure strict evaluation order: e → a → d → b → c → default
- "Follow usual schedule" indicates no urgent request (f = false)

Current observations and environment feedback always override this skill.