# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority based on organizational policies by checking conditions in order of urgency: urgent request (f), deadline/executive (d/e), service failure/business impact (a/b/c). Assign P0-P3 accordingly.

## Possible Strategies
1. **Check for urgent request (f)**: Explicit statements like "act immediately" trigger P0.
2. **Evaluate deadline (d) or executive sender (e)**: If no urgent request, check for deadline or executive involvement for P1.
3. **Assess service failure (a), business impact (b), or no workaround (c)**: These conditions determine P2.
4. **Default to P3**: If none of the above conditions are met.

## Retrieved Lessons
- **condition-evaluation-priority**: Prioritize urgent requests (f) over deadlines (d) or executives (e). 
- **mx-mx01-h16**: No workaround (c) alone does not trigger P3 if other urgent conditions exist.
- **mx-mx01-h09**: Business impact (b) combined with urgent request (f) requires standardized evaluation but is overridden by f.
- **mx-mx01-h10**: Use shared condition evaluation framework for consistency.
- **mx-mx01-h06**: Enforce strict condition evaluation order without overrides.
- **mx-mx01-h18**: Service failure (a) delegates to shared evaluation but does not override f.

## Execution Checklist
1. **Check for urgent request (f)**: 
   - Look for phrases like "urgent," "immediate action," or "please act immediately."
   - If present, assign **P0**.
2. **Check for deadline (d) or executive sender (e)**: 
   - If no urgent request, verify if a deadline is stated or sender is an executive.
   - If true, assign **P1**.
3. **Check for service failure (a), business impact (b), or no workaround (c)**: 
   - If no higher-priority conditions, assess these factors.
   - If true, assign **P2**.
4. **Default to P3**: 
   - If none of the above conditions are met, assign **P3**.

## Cautions
- **Urgent request (f) overrides all other conditions**, even if a deadline (d) or executive (e) is present.
- Ensure accurate identification of executive sender (e) and deadline (d) status.
- **Default to P3 only when all conditions (f, d/e, a/b/c) are false**.
- Verify that "no workaround" (c) does not trigger P3 if other urgent conditions exist.

Current observations and environment feedback always override this skill.