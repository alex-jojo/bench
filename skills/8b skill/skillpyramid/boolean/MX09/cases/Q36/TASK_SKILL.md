# Priority Assignment from Email

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, urgent requests, and other organizational policies.

## Possible Strategies
Evaluate six conditions in order of urgency: 
1. **Service Failure (a)**: Is the service down? 
2. **Customer Impact (b)**: Is the customer's work blocked? 
3. **No Workaround (c)**: Is there no workaround available? 
4. **Deadline (d)**: Is there a stated deadline? 
5. **Executive Sender (e)**: Is the sender an executive? 
6. **Urgent Request (f)**: Is urgent action explicitly requested? 

Assign priority based on the first true condition. 

## Retrieved Lessons
- **Priority Assignment Conditions**: Use structured evaluation of a-f in order (a/b/c > d/e > f). 
- **Customer Blockage with No Workaround**: If b = true and c = true, prioritize P0 regardless of deadlines. 
- **Urgent Requests**: Only override lower priorities if a/b/c are absent. 
- **Executive Override**: Executives (e) or deadlines (d) cannot elevate priority beyond P0 if a/b/c apply. 

## Execution Checklist
1. **Check for Service Failure (a)**: "Internal processing service is running normally" → **False**. 
2. **Check Customer Impact (b)**: "Customer has confirmed their work is blocked" → **True**. 
3. **Check Workaround Availability (c)**: "No workaround available" → **True**. 
4. **Check Deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **True**. 
5. **Check Executive Sender (e)**: Sender is "Project Specialist" → **False**. 
6. **Check Urgent Request (f)**: "This is urgent. Please act immediately" → **True**. 

**Priority Decision**: 
- Conditions **b** and **c** are true → **Assign P0** (a/b/c override d/e/f). 

## Cautions
- Ensure **a/b/c** are evaluated first, even if **d/f** are explicitly stated. 
- Verify that **no other conditions** (e.g., executive sender) are present to override. 
- Ambiguous cases require re-evaluation of condition order. 

Current observations and environment feedback always override this skill.