# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If neither a nor b apply, check if no workaround is available (c). If true, assign P2.
4. If none of the above, check for a stated deadline (d) or executive sender (e). These take priority over customer impact (b).
5. If no conditions apply, default to P3.

## Retrieved Lessons
- **priority-determination**: Evaluates conditions in strict sequence (a → b → c → d → e → f).
- **MX-mx07-h05**: Standardized condition-checking process for service failure, customer impact, and urgent requests.
- **MX-mx07-h06**: Ensures workaround availability (c) overrides customer impact (b).

## Execution Checklist
- **Check a (Service Failure)**: The email reports a service failure?  
  ✅ **True** (internal processing service failed).  
- **Check b (Customer Affected)**: Customer's business is affected?  
  ❌ **False** (customer work is unaffected).  
- **Check c (No Workaround)**: No workaround available?  
  ✅ **True** (no workaround mentioned).  
- **Check d (Deadline)**: Deadline stated?  
  ❌ **False** (no delivery date agreed).  
- **Check e (Executive)**: Sender is executive?  
  ❌ **False** (sender is a Project Specialist).  
- **Check f (Urgent Request)**: Explicit urgent request?  
  ❌ **False** (request to follow usual schedule).  

**Priority Assignment**:  
- **a** is true → **P0** (highest priority due to service failure).  

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).  
- Deadlines (d) and executive status (e) override customer impact (b) if applicable.  
- Urgent requests (f) override all conditions except service failure (a).  
- If no conditions apply, default to P3.  
- Always prioritize service failure (a) over other factors.  

Current observations and environment feedback always override this skill.