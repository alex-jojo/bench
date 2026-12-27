# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on organizational policy, evaluating conditions in order: service failure (a), (customer impact and no workaround or deadline) (b/c/d), and sender role/urgent request (e/f). The default is P3 if none apply.

## Possible Strategies
1. Check for service failure (a). If true, prioritize based on customer impact (b) and workaround (c).  
2. If a is false, evaluate (b AND c) OR d (deadline).  
3. If a and d are both true, prioritize d (deadline) over a.  
4. If a is true but customer is unaffected (b is false) and no workaround (c is true), prioritize P2.  
5. If sender is an executive (e) and deadline (d) is true, prioritize P0.  

## Retrieved Lessons
- **MX-mx03-h09**: Service failure (a) with unaffected customer (b false) → P2.  
- **MX-mx03-h04**: No workaround (c) → P2.  
- **MX-mx03-h19**: Deadline (d) + executive (e) → P0.  
- **MX-mx03-h08**: Conflict between a (service failure) and d (deadline) → prioritize d (P1).  

## Execution Checklist
1. **Check a (service failure)**:  
   - Email states "internal processing service has failed" → **a is true**.  
2. **Check b (customer impact)**:  
   - Customer confirms work is unaffected → **b is false**.  
3. **Check c (no workaround)**:  
   - "There is currently no workaround available" → **c is true**.  
4. **Check d (deadline)**:  
   - "Delivery must be completed by 09:00 on November 10" → **d is true**.  
5. **Check e (executive)**:  
   - Sender is COO (executive) → **e is true**.  
6. **Check f (urgent request)**:  
   - "Please follow up on the usual schedule" → **f is false**.  

**Decision Logic**:  
- **a is true**, so priority is determined by a.  
- However, **d is true** and **e is true**, which could override a.  
- According to condition order, **a takes precedence**, but **MX-mx03-h08** suggests deadlines (d) may override service failures (a) when both are true.  
- **MX-mx03-h09** explicitly states a (true) and b (false) → **P2**.  

**Final Priority**: **P2** (no workaround available, service failure confirmed, but customer unaffected).  

## Cautions
- Always evaluate conditions in strict order (a → b/c/d → e/f).  
- Deadlines (d) may override service failures (a) if both are true.  
- Executive role (e) and urgent requests (f) only apply if explicitly stated.  
- If feedback contradicts expected outcomes, re-evaluate condition interactions (e.g., d vs a).  
Current observations and environment feedback always override this skill.