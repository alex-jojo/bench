# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and sender role using organizational policy conditions.

## Possible Strategies
1. Check for executive sender (e) or service failure (a) → P0
2. If not, check for stated deadline (d) → P1
3. If not, check for business impact (b) and no workaround (c) → P2
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **executive-or-service-failure-p0**: P0 triggers for executives/service failures
- **mx-mx09-h02**: Prioritize P0 for executives/service failures, else apply business impact/no workaround rules
- **mx09-h17-deadline-priority**: Assign P2 for deadlines unless overridden by executive/service failure
- **mx-mx09-h04**: P0 for executives, service failures, urgent requests, or no workarounds

## Execution Checklist
1. **Check sender role (e)**: Is the sender an executive?  
   - *No* → Proceed to next condition  
   - *Yes* → Assign **P0**  

2. **Check service failure (a)**: Is there an explicit service failure reported?  
   - *No* → Proceed to next condition  
   - *Yes* → Assign **P0**  

3. **Check for deadline (d)**: Is there a stated deadline?  
   - *No* → Proceed to next condition  
   - *Yes* → Assign **P1**  

4. **Check business impact (b) and no workaround (c)**:  
   - *Customer business unaffected (b=false) and no workaround (c=true)* → Proceed to next condition  
   - *Both true* → Assign **P2**  

5. **Default**: If all previous conditions are false → Assign **P3**

## Cautions
- Conditions must be evaluated in strict order (P0 > P1 > P2 > P3)
- Ensure accurate identification of all six facts (a, b, c, d, e, f)
- Default to **P3** only when all conditions are explicitly false
- The email explicitly states "no workaround available" (c=true) but "customer's work is unaffected" (b=false), so (b AND c) is false

Current observations and environment feedback always override this skill.