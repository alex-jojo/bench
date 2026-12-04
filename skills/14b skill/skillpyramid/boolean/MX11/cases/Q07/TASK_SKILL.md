# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical Condition Evaluation to assign urgency levels (P0-P3) based on email content and organizational policy.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f) in sequence. The first true condition determines the priority. If all are false, use the default lowest priority (P3).

## Retrieved Lessons
- **email-priority-hierarchical-evaluation** provides the framework for hierarchical evaluation.
- **MX-mx11-h11** confirms the importance of checking for deadlines and workaround availability.
- **MX-mx11-h02** validates the need to check service status and customer impact explicitly.

## Execution Checklist
1. **Check Condition 1 (a AND b AND c):** 
   - If service failure (a), business impact (b), and no workaround (c) are all true → Assign **P0**.
2. **Check Condition 2 (d OR (b AND c) OR (e OR f)):** 
   - If a deadline (d) is stated, or business impact (b) + no workaround (c), or sender is executive (e) or urgent request (f) is present → Assign **P1**.
3. **Check Condition 3 (e OR f OR d):** 
   - If sender is executive (e), urgent request (f), or deadline (d) is present → Assign **P2**.
4. **Default:** 
   - Assign **P3** if none of the above conditions are met.

## Cautions
- **Order matters:** Lower conditions (P0) must be checked before higher ones (P1/P2).
- **Deadline (d) ambiguity:** A stated deadline always counts, regardless of proximity.
- **Urgent request (f) exclusion:** A request to "follow the usual schedule" negates f.
- **Service failure (a) alone is insufficient for P0:** Requires business impact (b) and no workaround (c) to be true.

Current observations and environment feedback always override this skill.