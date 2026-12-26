# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating three ordered conditions composed of six distinct facts (a-f) in sequence. The first true condition determines the priority, with P3 as the default if no conditions apply.

## Possible Strategies
1. **Condition 1**: Check for **(a AND b AND c)** → P0  
   **OR** **(a AND b)** with **c** false → P0  
   **OR** **(d AND f)** → P0  
   **OR** **(c AND d)** → P1  
   **OR** **(e AND f)** → P1  
2. **Condition 2**: If Condition 1 fails, check **(e AND f)** → P1/P2  
   **OR** **(c AND d)** → P1  
   **OR** **f** → P2  
3. **Condition 3**: If Conditions 1-2 fail, check **d** → P1  
   **OR** **e** → P2  
4. **Default**: If no conditions apply → **P3**

## Retrieved Lessons
- **mx-email-priority-evaluation-schema**: Provides condition structure with service failure, workaround, and deadline checks.  
- **mx-priority-evaluation-logic**: Defines urgency hierarchy with explicit requests overriding standard rules.  
- **MX-mx02-h07**: Emphasizes executive sender role in priority escalation.  
- **MX-mx02-h11**: Confirms **P0** when **a AND b AND c** are true, regardless of other factors.  

## Execution Checklist
1. **Parse Email**: Identify facts (a-f):  
   - **a**: Service failure? (False)  
   - **b**: Customer's business affected? (True)  
   - **c**: No workaround? (False)  
   - **d**: Deadline stated? (False)  
   - **e**: Executive sender? (True)  
   - **f**: Urgent/immediate action requested? (True)  

2. **Evaluate Conditions in Sequence**:  
   - **Condition 1**:  
     - **(a AND b AND c)** → False  
     - **(a AND b)** → False  
     - **(d AND f)** → False  
     - **(c AND d)** → False  
     - **(e AND f)** → **True** → **Assign P1**  

   - **Condition 2**: Skipped (Condition 1 was true).  

   - **Condition 3**: Skipped.  

3. **Final Priority**: **P1**  

## Cautions
- **Strict Order**: Conditions must be evaluated in sequence (1 → 2 → 3).  
- **No Fact Reuse**: Each of the six facts (a-f) must be used **exactly once** across all conditions.  
- **Deadline Alone**: A deadline (d) alone does not justify **P1** unless paired with **f** or **c**.  
- **Executive Sender**: **e** (executive sender) alone does not justify **P2** unless paired with **f**.  
- **Default Rule**: **P3** is only applied when **no conditions** are met.  

Current observations and environment feedback always override this skill.