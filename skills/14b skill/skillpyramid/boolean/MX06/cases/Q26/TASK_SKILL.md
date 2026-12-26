# Email Priority Evaluation Framework  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Classify service-related emails into priority levels (P0-P3) using a structured evaluation of conditions (a-f) in sequence.  

## Possible Strategies  
1. Evaluate conditions in strict order: (a AND b) → P0, then (c AND d) → P1, then (d OR f) → P2, defaulting to P3 if none apply.  
2. Confirm explicit urgency markers (f) and sender role (e) as modifiers without overriding the hierarchy.  

## Retrieved Lessons  
- **hierarchical-priority-evaluation-framework**: Conditions must be evaluated in sequence, with (a AND b) > (c AND d) > (d OR f).  
- **priority-assignment-framework**: Executive sender (e) and urgency (f) influence but do not override the primary hierarchy.  
- **MX-mx06-h03**: If f is explicitly stated (e.g., "urgent" or "immediate action"), prioritize P2 unless higher conditions apply.  

## Execution Checklist  
1. **Check Condition 1 (a AND b):**  
   - a = Service failure? (False: "service is running normally")  
   - b = Business affected? (False: "customer work is unaffected")  
   - If both true → Assign **P0**.  

2. **Check Condition 2 (c AND d):**  
   - c = No workaround? (False: "workaround is available")  
   - d = Deadline stated? (False: "no delivery date agreed")  
   - If both true → Assign **P1**.  

3. **Check Condition 3 (d OR f):**  
   - d = Deadline stated? (False)  
   - f = Urgent request? (True: "This is urgent. Please act immediately")  
   - If either true → Assign **P2**.  

4. **Default to P3** if all conditions are false.  

## Cautions  
- Ensure "urgent" or "immediate action" in the email explicitly triggers f (e.g., avoid assuming urgency from context).  
- Do not override the condition hierarchy with executive sender (e) unless explicitly stated in retrieved skills (e.g., e + f → P0 in some cases).  
- If "workaround available" is ambiguous, re-evaluate c to avoid misclassifying P1.  

Current observations and environment feedback always override this skill.