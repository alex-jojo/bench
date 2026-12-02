# Priority Determination Based on Email Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
Evaluate the email content to determine if any of the six conditions (a-f) are true in sequence. The first true condition dictates the priority. If none are true, default to P3.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Uses a hierarchical condition check to assign priorities based on service failure, customer impact, no workaround, deadline, executive sender, or urgent request.

## Execution Checklist
1. **Check condition a (Service failure)**: Is the email reporting a service failure?  
   - **False** (Service is running normally).  
2. **Check condition (b AND c) OR d**:  
   - **b (Customer's business affected)**: True (customer's work is blocked).  
   - **c (No workaround)**: False (workaround is available).  
   - **d (Deadline)**: False (no agreed delivery date).  
   - **Result**: False (since (b AND c) is false and d is false).  
3. **Check condition e (Executive sender)**:  
   - **False** (Sender is a Project Specialist).  
4. **Check condition f (Urgent request)**:  
   - **False** (Sender asks to follow the usual schedule).  
5. **Default**: Assign **P3** (no conditions met).

## Cautions
- Conditions must be evaluated in strict order (a → (b AND c) OR d → e → f).  
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true.  
- Default (P3) applies only when none of the conditions are true.  
- Ensure the email content is fully parsed for all six conditions.