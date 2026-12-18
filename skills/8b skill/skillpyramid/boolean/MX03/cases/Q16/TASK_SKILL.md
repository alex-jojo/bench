# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority levels (P0-P3) to emails based on service failures, customer impact, deadlines, executive senders, or urgent requests using a structured evaluation framework.

## Possible Strategies
1. **Check for explicit urgency (f)**: If the email explicitly states urgent or immediate action, prioritize P0.
2. **Evaluate service failure (a)**: If a service failure is reported, assign P0.
3. **Assess customer impact and deadlines (b ∧ c) ∨ d**: If customer business is affected and no workaround exists, or a deadline is stated, assign P1.
4. **Check for executive sender (e)**: If the sender is an executive, assign P2.
5. **Default to P3**: If none of the above conditions apply, assign P3.

## Retrieved Lessons
- **mx-mx03-h03**: Explicit urgent requests (f) trigger immediate action (P0), overriding other conditions.
- **mx-mx03-h17**: Deadline (d) and urgent request (f) co-occurrence requires P1, but this case does not apply here.
- **condition-evaluation-priority**: Evaluates conditions in strict order (a → (b ∧ c) ∨ d → e ∨ f) to determine priority.

## Execution Checklist
1. **Check if the email explicitly states urgency (f)**:  
   - If **true**, assign **P0** (overrides all other conditions).  
   - If **false**, proceed to next step.  

2. **Check for service failure (a)**:  
   - If **true**, assign **P0**.  
   - If **false**, proceed to next step.  

3. **Check for customer impact (b) and no workaround (c), or deadline (d)**:  
   - If **(b ∧ c) ∨ d** is **true**, assign **P1**.  
   - If **false**, proceed to next step.  

4. **Check if sender is an executive (e)**:  
   - If **true**, assign **P2**.  
   - If **false**, proceed to next step.  

5. **Default to P3**:  
   - If no conditions are met, assign **P3**.

## Cautions
- **Explicit urgency (f)** takes precedence over all other conditions, even if deadlines or executive senders are involved.  
- **Deadline (d)** and **urgent request (f)** co-occurrence (P1) does not apply here, as no deadline is stated.  
- **Condition order is critical**: Always evaluate a → (b ∧ c) ∨ d → e ∨ f strictly.  
- **No manual overrides**: Follow the shared evaluation framework without altering condition priorities.

Current observations and environment feedback always override this skill.