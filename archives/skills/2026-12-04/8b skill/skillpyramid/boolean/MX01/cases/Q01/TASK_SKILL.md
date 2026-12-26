# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies email priority into P0-P3 based on organizational policies, prioritizing urgent requests, executive involvement, deadlines, and service impact.

## Possible Strategies
1. Check for explicit urgent request (f) first
2. Evaluate deadline (d) or executive sender (e) next
3. Assess service failure (a), business impact (b), or workaround availability (c) if needed
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Condition-evaluation-priority: Use ordered condition checks (f > d/e > a/b/c)
- mx-mx01-h09: Executive sender (e) + business impact (b) combination triggers P0
- mx-mx01-h16: No workaround (c) with no urgent conditions defaults to P3
- mx-mx01-h10: Shared condition evaluation framework for consistent prioritization
- mx-mx01-h06: Policy-compliant delegation to standardized condition evaluation

## Execution Checklist
1. **Check urgent request (f)**: 
   - Look for explicit "urgent", "immediate", or "asap" requests
   - The email says "Please follow up on the usual schedule" → f is **false**

2. **Check deadline (d) or executive (e)**: 
   - Deadline: "delivery must be completed by 09:00 on November 10" → d is **true**
   - Sender: "Chief Operating Officer" → e is **true**
   - Since both d and e are true, this triggers **P1** priority

3. **Check service impact (a/b/c)**: 
   - Service failure (a): "internal processing service is running normally" → a is **false**
   - Business impact (b): "customer's work is blocked" → b is **true**
   - Workaround (c): "workaround is available" → c is **false**
   - These would trigger P2 if d/e were false, but since d/e are true, they are irrelevant

## Cautions
- Always evaluate conditions in strict order: f > d/e > a/b/c
- Deadline (d) and executive (e) have higher priority than business impact (b)
- The presence of a workaround (c) does not override d/e conditions
- Default to P3 only when all conditions (f, d/e, a/b/c) are explicitly false

Current observations and environment feedback always override this skill.