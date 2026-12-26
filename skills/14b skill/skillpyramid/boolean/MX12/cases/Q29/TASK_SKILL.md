# Email Priority Hierarchy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a strict hierarchical evaluation of service status, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in sequence: a (service failure) → b (customer impact) → c (workaround) → d (deadline) → e (executive sender) → f (urgent request). Assign priority based on the first true condition, defaulting to P3 if none apply.

## Retrieved Lessons
- **email-priority-hierarchy-abstract-framework**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f). Lower-priority conditions cannot override higher-priority matches.
- **email-priority-determination-via-condition-hierarchy**: (a AND b AND c) → P0; (b AND e) → P1; (c AND f) → P2; (d AND e) → P1; f → P0.
- **MX-mx12-h02**: A deadline (d) alone does not justify higher priority without service failure (a) or customer impact (b). Default to P3 when no conditions are met.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - In this case: Service is "running normally" → a = false.

2. **Assess business impact (b)**: Is the customer's business affected?  
   - In this case: Customer work is "proceeding normally and is unaffected" → b = false.

3. **Verify workaround availability (c)**: Is no workaround available?  
   - In this case: "A workaround is available" → c = false.

4. **Identify deadline (d)**: Is a deadline explicitly stated?  
   - In this case: "No delivery date or completion deadline" → d = false.

5. **Confirm executive sender (e)**: Is the sender an executive?  
   - In this case: Sender is a "Project Specialist" (not explicitly an executive) → e = false.

6. **Detect urgent request (f)**: Does the sender request urgent/immediate action?  
   - In this case: "Please follow up on the usual schedule" → f = false.

7. **Default to P3**: If no conditions are true, assign P3.

## Cautions
- Strictly follow the evaluation sequence (a → b → c → d → e → f). Overrides depend on explicit policy.
- "Follow the usual schedule" explicitly negates f (urgent request).
- A deadline (d) alone does not justify higher priority without service failure (a) or customer impact (b).
- Default to P3 when no conditions are met.

Current observations and environment feedback always override this skill.