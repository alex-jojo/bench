# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests using a hierarchical condition check.

## Possible Strategies
1. Check for service failure (a) and executive sender (e) → P0
2. Check for customer impact (b) or deadline (d) → P1
3. Check for no workaround (c) and urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **MX-mx08-priority-determination**: Uses service failure (a), customer impact (b), workaround (c), deadlines (d), executive status (e), and urgent request (f) facts to evaluate priority in strict condition order.

## Execution Checklist
1. **Check service failure (a) and executive sender (e)**:  
   - Service failure: "internal processing service has failed" → true  
   - Executive sender: "Chief Operating Officer" → true  
   → Assign **P0** (Immediate action required)

2. **Check customer impact (b) or deadline (d)**:  
   - Customer impact: "customer's work is blocked" → true  
   → P0 already applied, skip

3. **Check no workaround (c) and urgent request (f)**:  
   - No workaround: "currently no workaround available" → true  
   - Urgent request: "follow up on the usual schedule" → false  
   → P2 not applicable

4. **Default to P3**:  
   → P0 already applied, skip

## Cautions
- Conditions must be evaluated in strict order (1 → 2 → 3).  
- Deadlines (d) and executive status (e) do not override service failures (a).  
- Urgent requests (f) only apply if explicitly stated in the email.  
- Always verify that all six facts (a-f) are evaluated exactly once across the three conditions.  
- Current observations and environment feedback always override this skill.