# Email Priority Evaluation Framework  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence.  

## Possible Strategies  
Evaluate three ordered conditions in strict sequence:  
1. **Condition 1**: Service failure (a) + business impact (b) + no workaround (c) → P0.  
2. **Condition 2**: Deadline (d) + executive sender (e) → P1.  
3. **Condition 3**: Urgent request (f) → P2.  
4. **Default**: If none apply → P3.  

## Retrieved Lessons  
- **hierarchical-priority-evaluation-framework**: Confirms that conditions must be evaluated in sequence, with executive sender (e) and urgency (f) influencing interpretations but not overriding the hierarchy.  
- **MX-mx06-h15**: Highlights that (b AND c) → P1, but in this framework, (a AND b AND c) is required for P0.  
- **priority-assignment-framework**: Emphasizes that the default (P3) is only used when all conditions are false.  

## Execution Checklist  
1. **Check Condition 1**:  
   - Confirm if the email reports a service failure (a = true), the customer’s business is affected (b = true), and no workaround is available (c = true).  
   - If all true → Assign **P0**.  

2. **Check Condition 2 (if Condition 1 is false)**:  
   - Confirm if a deadline is stated (d = true) and the sender is an executive (e = true).  
   - If both true → Assign **P1**.  

3. **Check Condition 3 (if Conditions 1 and 2 are false)**:  
   - Confirm if the sender explicitly requests urgent action (f = true).  
   - If true → Assign **P2**.  

4. **Default (if all conditions are false)**:  
   - Assign **P3**.  

## Cautions  
- **Strict Condition Order**: Conditions must be evaluated in the specified sequence; skipping or reordering may lead to incorrect priority assignments.  
- **Executive Sender Verification**: Confirm the sender’s role explicitly (e.g., "Chief Operating Officer") to validate condition 2.  
- **Deadline Parsing**: Ensure deadlines are parsed correctly (e.g., "09:00 on November 10" is valid).  
- **Urgency Request Ambiguity**: If the sender requests "usual schedule" (as in this email), **f = false** even if a deadline exists.  

Current observations and environment feedback always override this skill.