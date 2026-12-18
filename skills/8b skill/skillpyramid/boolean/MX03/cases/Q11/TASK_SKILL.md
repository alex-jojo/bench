# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority levels (P0-P3) to emails based on urgency, service failure, customer impact, and explicit requests for action.

## Possible Strategies
1. **Check for explicit urgency (f)**: If the sender requests immediate action, prioritize as P0.
2. **Evaluate service failure (a)**: If a service failure is reported, assign P0 unless overridden by higher-priority conditions.
3. **Assess business impact (b) and workaround (c)**: If the customer is affected and no workaround exists, assign P1.
4. **Check for deadlines (d)**: If a deadline is stated, assign P1 unless overridden by higher-priority conditions.
5. **Executive sender (e)**: If the sender is an executive, assign P2 unless overridden by higher-priority conditions.
6. **Default to P3**: If no conditions apply, assign P3.

## Retrieved Lessons
- **mx-mx03-h03**: Explicit urgent requests (f) directly map to P0, overriding other conditions.
- **mx-mx03-h17**: Co-occurring deadlines (d) and urgent requests (f) require special handling, but deadlines alone do not override urgent requests.
- **condition-evaluation-priority**: Establishes evaluation order (a → (b ∧ c) ∨ d → e ∨ f) and priority mapping (P0-P3).

## Execution Checklist
1. **Identify urgent request (f)**: Check if the email explicitly states "urgent" or "immediate action."  
   - Example: "This is urgent. Please act immediately..." → **f = true**.
2. **Check service failure (a)**: Confirm if the email reports a service failure.  
   - Example: "internal processing service has failed" → **a = true**.
3. **Verify customer impact (b) and workaround (c)**: Determine if the customer's work is affected and if a workaround exists.  
   - Example: "customer has confirmed their work is proceeding normally" → **b = false**; "workaround is available" → **c = false**.
4. **Detect deadlines (d)**: Look for stated deadlines or completion dates.  
   - Example: "no agreed delivery date" → **d = false**.
5. **Confirm sender role (e)**: Check if the sender is an executive.  
   - Example: "Project Specialist" → **e = false**.
6. **Apply priority rules**:  
   - If **f = true**, assign **P0**.  
   - Else if **a = true**, assign **P0**.  
   - Else if **(b ∧ c) ∨ d = true**, assign **P1**.  
   - Else if **e = true**, assign **P2**.  
   - Else, assign **P3**.

## Cautions
- **Ambiguous conditions**: If multiple conditions apply (e.g., both a and f are true), prioritize **f** over **a**.  
- **Deadline overrides**: Only override P0 for urgent requests if both **d** and **f** are true (handled by mx-mx03-h17).  
- **Executive senders**: Ensure **e** is evaluated only if no higher-priority conditions are met.  
- **Default to P3**: If no conditions are explicitly met, use P3 as the fallback.  

Current observations and environment feedback always override this skill.