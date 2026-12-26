# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating conditions in a predefined hierarchy, where earlier conditions override later ones.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check for service failure + business impact + no workaround (P0)
2. Check for (deadline + executive sender) or (deadline + urgent request) (P1)
3. Check for urgent request alone (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- "Priority-Evaluation-By-Condition-Order" confirms the exact hierarchical condition sequence (P0 → P1 → P2 → P3)
- "Hierarchical-Email-Priority-Evaluation" validates the override logic structure
- "MX-mx05-h04" demonstrates that (d ∧ e) maps to P1 when f is false
- "MX-mx05-h16" shows that a, b, c, e without d or f results in P1, not P0
- "MX-mx05-h15" confirms that d alone with ¬f results in P3

## Execution Checklist
1. **Identify facts**: 
   - a (service failure): False (service is running normally)
   - b (business impact): True (customer work is blocked)
   - c (no workaround): False (workaround is available)
   - d (deadline): False (no deadline agreed)
   - e (executive sender): True (COO)
   - f (urgent request): False (follow usual schedule)

2. **Condition Evaluation**:
   - **P0 Check**: a ∧ b ∧ c → False (a and c are false)
   - **P1 Check**: (d ∧ e) ∨ (d ∧ f) → False (d is false)
   - **P2 Check**: f → False
   - **Default**: Assign P3

3. **Final Priority**: P3

## Cautions
- Requires precise fact extraction from email content
- Assumes no overlapping condition triggers
- Depends on accurate sender role identification
- Deadlines (d) must be explicitly stated to trigger P1
- Executive sender (e) alone does not override absence of d or f

Current observations and environment feedback always override this skill.