# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six key facts: service failure, customer impact, no workaround, deadline, executive sender, and urgent request. The priority is determined by the first true condition in the ordered sequence of a, b, c, with the default being P3.

## Possible Strategies
1. **Check for service failure (a)**: If true, prioritize P0.
2. **Check for customer impact (b)**: If true, prioritize P2.
3. **Check for no workaround (c)**: If true, prioritize P0.
4. **Check for deadline (d)**: If true, prioritize P0.
5. **Check for executive sender (e)**: If true, prioritize P0.
6. **Check for urgent request (f)**: If true, prioritize P0.
7. **Default**: If none of the above, prioritize P3.

## Retrieved Lessons
- **MX-mx10-h03**: If customer impact (b) and no workaround (c) are true, prioritize P2.
- **MX-mx10-h14**: If no workaround (c) is true, prioritize P0.
- **MX-mx10-h12**: If no workaround (c) or urgent request (f) is true, prioritize P0.
- **MX-mx10-h13**: If service failure (a) and customer impact (b) are true, prioritize P1.
- **MX-mx10-h04**: If service failure (a) is true, prioritize P0.

## Execution Checklist
1. **Check if service failure (a) is true**: 
   - The email states "internal processing service is running normally" → **a is false**.
2. **Check if customer impact (b) is true**: 
   - The customer's work is blocked → **b is true**.
3. **Check if no workaround (c) is true**: 
   - "There is currently no workaround available" → **c is true**.
4. **Check if deadline (d) is true**: 
   - "We have not agreed on a delivery date" → **d is false**.
5. **Check if executive sender (e) is true**: 
   - Sender is "Project Specialist" → **e is false**.
6. **Check if urgent request (f) is true**: 
   - "This is urgent. Please act immediately" → **f is true**.

## Cautions
- **Order of conditions**: Always evaluate a → b → c first. External factors (e.g., executive sender, urgent request) do not override the first true condition.
- **Ambiguity**: If multiple conditions (e.g., b and c) are true, the first true condition (b) determines the priority.
- **Default**: If none of a, b, c are true, default to P3.