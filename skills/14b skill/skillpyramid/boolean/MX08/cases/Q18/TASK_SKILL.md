# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating conditions involving service failure (a), business impact (b), workaround availability (c), deadlines (d), executive sender (e), and explicit urgency requests (f).

## Possible Strategies
1. Check for **a (service failure)**, **b (business impact)**, and **c (no workaround)** in sequence. If all true, assign **P0** immediately.
2. If **d (deadline)** is stated and **e (executive sender)** is true, assign **P1**.
3. If **d (deadline)** is stated or **f (urgent request)** is true, assign **P1** or **P2** based on presence of **b** or **c**.
4. If **b (business impact)** is true and **c (no workaround)** is available, assign **P2**.
5. Default to **P3** if none of the above conditions apply.

## Retrieved Lessons
- **email-priority-evaluation-framework**: Hierarchical condition evaluation with strict order (a → b → c → d → e → f).
- **MX-mx08-h20**: P0 is assigned if a, b, and c are all true. Deadline (d) and sender role (e) are irrelevant in this case.
- **MX-mx08-h18**: If b (business impact) and c (no workaround) are true, assign **P1** even if a (service failure) is false.

## Execution Checklist
1. **Check a, b, c**: 
   - If all true → **P0**
   - If any false → Proceed to next condition.
2. **Check d and e**:
   - If both true → **P1**
   - If only d is true → Check for **b** or **c** to assign **P1** or **P2**.
3. **Check b and c**:
   - If both true → **P2**
4. **Default**:
   - If none of the above apply → **P3**

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).
- **P0** takes precedence over all other conditions.
- **P3** is only used when no higher conditions apply.
- **Executive sender (e)** and **urgency (f)** influence **P1/P2** but do not override **P0**.
- Avoid assuming command availability for action space; use only the provided `allowed_values_for_label`.

Current observations and environment feedback always override this skill.