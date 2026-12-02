# Email Priority Determination Based on Condition Evaluation Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first. The priority is determined by the first true condition in the sequence (a → b AND c → d, e, f → default), with P0 being the highest and P3 the lowest.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (service failure), then (b AND c) (customer affected + no workaround), then d (deadline), e (executive sender), or f (urgent request) in sequence. The first true condition dictates the priority.
2. **Default to P3**: If none of the conditions are true, assign P3.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Enforces strict condition order (a → b AND c → d, e, f → default) to ensure accurate priority assignment.
- **MX-mx02-h08**: Ensures conditions are checked in the exact sequence defined by the organizational policy.

## Execution Checklist
1. **Check Condition a (Service Failure)**:  
   - Is the email reporting a service failure?  
   - **False** (service is running normally).  

2. **Check Condition b AND c (Customer Affected + No Workaround)**:  
   - Is the customer's business affected?  
   - **False** (customer confirmed work is unaffected).  
   - Is no workaround available?  
   - **False** (workaround is available).  

3. **Check Condition d, e, or f (Deadline, Executive, Urgent Request)**:  
   - Is a deadline stated?  
   - **True** (delivery must be completed by 09:00 on November 10).  
   - Is the sender an executive?  
   - **True** (Chief Operating Officer).  
   - Is there an explicit urgent request?  
   - **False** (request to follow the usual schedule).  

   **First true condition is d (deadline)** → Assign **P2**.

## Cautions
- **Condition Order Matters**: Conditions must be evaluated strictly in the sequence (a → b AND c → d, e, f → default).  
- **Environmental Feedback Overrides**: Current observation and feedback always override the skill's logic.  
- **Use Each Fact Exactly Once**: All six facts (a-f) must be evaluated once across the conditions.  
- **Executive or Urgent Requests Do Not Override**: Unless explicitly stated in the policy, executive involvement (e) or urgent requests (f) do not override earlier conditions.  

Current observations and environment feedback always override this skill.