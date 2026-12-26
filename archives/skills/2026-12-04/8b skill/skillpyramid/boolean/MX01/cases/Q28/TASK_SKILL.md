# Email Priority Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on urgency, deadlines, service impact, and business relevance using organizational policy guidelines.

## Possible Strategies
1. Check for explicit urgent request (f) - P0
2. Evaluate deadline (d) or executive sender (e) - P1
3. Assess service failure (a), business impact (b), or no workaround (c) - P2
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **condition-evaluation-priority**: Prioritize urgent requests (f) over deadlines/executives (d/e), which in turn override service impact (a/b/c)
- **mx-mx01-h16**: Assign P3 only when no workaround (c) exists and no other urgent conditions apply
- **mx-mx01-h06**: Enforce strict condition evaluation order for policy consistency
- **mx-mx01-h18**: Use shared condition evaluation framework for service failure (a) cases

## Execution Checklist
1. **Check urgent request (f)**: 
   - Look for explicit requests like "urgent", "immediate", or "asap"
   - If found → **P0**

2. **Check deadline (d) or executive sender (e)**: 
   - Identify deadlines ("by [date]", "must be completed by")
   - Verify sender role (executive titles)
   - If either is true → **P1**

3. **Check service failure (a), business impact (b), or no workaround (c)**: 
   - Confirm service failure ("system down", "service unavailable")
   - Verify business impact ("affects operations", "blocks work")
   - Check workaround availability ("workaround exists", "alternative solution")
   - If any of these are true → **P2**

4. **Default to P3** if all conditions are false

## Cautions
- **Condition order is critical**: Urgent requests override all other factors
- **Ambiguous claims**: "Customer work is unaffected" negates business impact (b)
- **Workaround availability**: "Verified workaround" means (c) is false
- **Deadline interpretation**: "Follow usual schedule" negates explicit deadlines (d)
- **Executive verification**: Confirm sender role before assuming (e) is true

Current observations and environment feedback always override this skill.