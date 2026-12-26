# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of six conditions (a-f) as defined by organizational policy.

## Possible Strategies
1. **Condition 1**: If service failure (a), business impact (b), and no workaround (c) are all true → Assign **P0**.
2. **Condition 2**: If deadline (d) is stated, or (business impact (b) + no workaround (c)), or (executive sender (e) or urgent request (f)) → Assign **P1**.
3. **Condition 3**: If executive sender (e), urgent request (f), or deadline (d) is present → Assign **P2**.
4. **Default**: Assign **P3** if none of the above conditions are met.

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Confirms the structured evaluation of conditions in order, with P0 overriding lower priorities if met.
- **MX-mx11-h11**: Highlights that a stated deadline (d) triggers P1 even if service failure (a) is present, but this may depend on the exact condition hierarchy.
- **MX-mx11-h02**: Clarifies that P0 requires all three (a, b, c) to be true, and P2 is triggered by any single condition (e.g., d, e, f).

## Execution Checklist
1. **Check Condition 1**:
   - Confirm service failure (a): Service is **normal** → **False**.
   - Confirm business impact (b): Customer work is **blocked** → **True**.
   - Confirm no workaround (c): No workaround exists → **True**.
   - **Result**: (a AND b AND c) = **False** → Skip to Condition 2.

2. **Check Condition 2**:
   - Confirm deadline (d): Delivery must be completed by 09:00 on November 10 → **True**.
   - Confirm (b AND c): Both true → **True**.
   - Confirm (e OR f): Sender is not an executive (e = **False**), but urgent request (f = **True**) → **True**.
   - **Result**: (d OR (b AND c) OR (e OR f)) = **True** → Assign **P1**.

3. **Check Condition 3** (Not needed as Condition 2 is already true).

4. **Default** (Not needed as Condition 2 is true).

## Cautions
- **Order Matters**: Lower conditions (P0) must be checked before higher ones (P1/P2).
- **Deadline Ambiguity**: A stated deadline (d) always counts, regardless of proximity.
- **Urgent Request (f)**: A request to "follow the usual schedule" negates f. Here, "This is urgent. Please act immediately" confirms f is true.
- **Service Failure (a)**: Even if a is true, P0 requires **all three** (a, b, c) to be true. In this case, a is false, so P0 is not applicable.

Current observations and environment feedback always override this skill.