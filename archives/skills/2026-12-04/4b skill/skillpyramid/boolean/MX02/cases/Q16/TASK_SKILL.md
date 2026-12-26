# Email Priority Determination Based on Condition Evaluation Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first.

## Possible Strategies
Evaluate conditions in order: a (service failure), (b AND c) (customer affected and no workaround), d (deadline), then e (executive) and f (urgent request). Assign priority based on the first true condition, or default if none apply.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Condition order (a → b AND c → d, e, f → default) and mapping to priority levels.
- **MX-mx02-h06**: Delegation to condition-based prioritization.
- **MX-mx02-h19**: Standardized atomic process for condition evaluation.

## Execution Checklist
1. **Check Condition a (Service Failure)**:  
   - The email states the internal processing service is running normally → **a = false**.

2. **Check Condition (b AND c) (Customer Affected + No Workaround)**:  
   - Customer's work is blocked (b = true), but a workaround is available (c = false) → **(b AND c) = false**.

3. **Check Condition d (Deadline Stated)**:  
   - No agreed delivery date or deadline is mentioned → **d = false**.

4. **Check Condition e (Executive Involvement) and f (Urgent Request)**:  
   - Sender is a Project Specialist (e = false).  
   - Sender explicitly requests immediate action: "This is urgent. Please act immediately..." → **f = true**.

**Priority Assigned**: **P2** (first true condition is f).

## Cautions
- Conditions must be evaluated in strict order (a → b AND c → d → e and f).  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  
- Default (P3) applies only when none of the conditions are true.  
- Always verify against organizational policy and example cases (e.g., f overrides only if explicitly stated).  

Current observations and environment feedback always override this skill.