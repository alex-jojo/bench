# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, urgent requests, deadlines, and sender role according to organizational policy.

## Possible Strategies
1. **Check for explicit urgent request (f)**: The sender's demand for immediate action overrides other factors.
2. **Evaluate service failure (a) and business impact (b)**: If both are true and no workaround exists (c), prioritize P0.
3. **Check for deadlines (d) or executive sender (e)**: These influence priority but only after urgent requests.
4. **Default to P3** if none of the above conditions apply.

## Retrieved Lessons
- **Urgent requests (f)**: Explicit demands for immediate action (e.g., "act immediately") directly trigger **P0**, overriding service failures or deadlines. 
- **Service failure + business impact + no workaround (a AND b AND c)**: This combination also triggers **P0**, but only if **f** is false. 
- **Deadlines (d)**: Stated deadlines map to **P2** unless overridden by higher-priority conditions like **f**. 
- **Executive senders (e)**: While executives may imply urgency, their emails default to **P3** unless other conditions (like **f**) are met. 

## Execution Checklist
1. **Identify urgent request (f)**: Look for phrases like "urgent," "immediate action," or "reply as soon as possible."  
   - Example: "This is urgent. Please act immediately" → **f = true**.  
2. **Check service failure (a)**: Confirm if the email states a service is down or non-functional.  
   - Example: "internal processing service has failed" → **a = true**.  
3. **Assess business impact (b)**: Determine if the customer's operations are blocked or delayed.  
   - Example: "customer has confirmed their work is blocked" → **b = true**.  
4. **Verify workaround availability (c)**: Check if a solution is available to mitigate the issue.  
   - Example: "workaround is available" → **c = false**.  
5. **Detect deadlines (d)**: Look for explicit completion dates or time-sensitive requirements.  
   - Example: "delivery date or completion deadline" → **d = false**.  
6. **Confirm sender role (e)**: Identify if the sender is an executive (e.g., "Chief Operating Officer").  
   - Example: "Yue Lin, Chief Operating Officer" → **e = true**.  
7. **Apply priority rules**:  
   - If **f = true** → **P0**  
   - Else if **a AND b AND c = true** → **P0**  
   - Else if **d = true** → **P2**  
   - Else if **e = true** → **P3**  
   - Else → **P3** (default)  

## Cautions
- **Urgent requests (f)** always override other conditions, even if deadlines or service failures exist.  
- **Deadlines (d)** map to **P2** but may be downgraded if **f** is true.  
- **Executive senders (e)** default to **P3** unless other conditions (like **f**) are met.  
- Avoid assuming deadlines override service failures unless explicitly stated in policy.  

Current observations and environment feedback always override this skill.