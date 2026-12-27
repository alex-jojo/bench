# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a hierarchical condition check, prioritizing service failures, customer impact, and other critical factors before applying defaults.

## Possible Strategies
1. Check if the email reports a service failure (a) or deadline (d). If true, assign P0.
2. If not, check if the customer's business is affected (b) or sender is executive (e). If true, assign P1.
3. If not, check if no workaround is available (c) or urgent request (f). If true, assign P2.
4. If none apply, assign P3.

## Retrieved Lessons
- MX-mx08-priority-determination: Uses service failure, customer impact, workaround, deadline, executive, and urgent request factors to determine priority.

## Execution Checklist
- **Check Condition 1**: Is the email reporting a service failure (a) or stating a deadline (d)?  
  - Service failure: "internal processing service is running normally" → false.  
  - Deadline: "no agreed delivery date" → false.  
  - **Result**: Condition 1 is false.  

- **Check Condition 2**: Is the customer's business affected (b) or sender is an executive (e)?  
  - Customer impact: "customer's work is proceeding normally" → false.  
  - Executive status: "Project Specialist" → false.  
  - **Result**: Condition 2 is false.  

- **Check Condition 3**: Is no workaround available (c) or urgent request (f)?  
  - No workaround: "currently no workaround available" → true.  
  - Urgent request: "follow up on usual schedule" → false.  
  - **Result**: Condition 3 is true → Assign **P2**.

## Cautions
- Conditions are evaluated in strict order (1 → 2 → 3).  
- Deadlines (d) and executive status (e) do not override service failures (a).  
- Urgent requests (f) override other conditions only if explicitly stated.  
- Current observations and environment feedback always override this skill.