# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority as P0-P3 based on service failure, customer impact, deadlines, executive senders, and urgent requests using organizational policy.

## Possible Strategies
1. Check for service failure (a) - highest priority
2. If no service failure, check customer impact (b) and workaround availability (c)
3. If no service failure or customer impact, evaluate deadline/urgency (d/e/f)
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **evaluate-priority-conditions**: Service failure (a) always triggers P0, overriding other factors
- **mx08-h01**: Executive senders (e) only influence priority when earlier conditions (a/b/c/d) are false
- **mx-mx08-h16**: Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**
2. **Verify customer impact (b)**: "customer has confirmed their work is proceeding normally" → **False**
3. **Check workaround availability (c)**: "no workaround available" → **True** (but irrelevant due to a being true)
4. **Check deadline (d)**: "no agreed delivery date" → **False**
5. **Check executive sender (e)**: "Project Specialist" → **False**
6. **Check urgent request (f)**: "follow up on the usual schedule" → **False**

## Cautions
- Service failure (a) takes precedence over all other conditions
- "Follow usual schedule" explicitly negates urgent request (f)
- No deadline (d) or executive (e) status affects priority when a is true

Current observations and environment feedback always override this skill.