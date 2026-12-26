# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and sender role.

## Possible Strategies
1. **Identify facts**: Check for service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f).
2. **Apply condition order**: 
   - **Condition 1**: `(a AND b) OR c` → P1 (no workaround or service failure with impact)
   - **Condition 2**: `d` → P0 (deadline)
   - **Condition 3**: `e AND f` → P2 (executive + urgent request)
3. **Default**: P3 if all conditions fail.

## Retrieved Lessons
- **Condition 1** (no workaround or service failure with impact) triggers **P1**.
- **Condition 2** (deadline) overrides earlier conditions and maps to **P0**.
- **Condition 3** (executive + urgent request) maps to **P2**.
- **Default** (no conditions met) assigns **P3**.

## Execution Checklist
1. **Check facts**:
   - **a (service failure)**: "internal processing service has failed" → **True**
   - **b (business affected)**: "customer's work is proceeding normally" → **False**
   - **c (no workaround)**: "no workaround available" → **True**
   - **d (deadline)**: "delivery must be completed by 09:00 on November 10" → **True**
   - **e (executive)**: "sender is Chief Operating Officer" → **True**
   - **f (urgent request)**: "follow the usual schedule" → **False**
2. **Evaluate conditions**:
   - **Condition 1**: `(a AND b) OR c` → `(False) OR True` → **True** (P1)
   - **Condition 2**: `d` → **True** (P0)
   - **Condition 3**: `e AND f` → `True AND False` → **False**
3. **Select priority**:
   - **Condition 1** is true → **P1** (overrides Condition 2 and 3)

## Cautions
- **Deadline (d)** only overrides if **Condition 1** is false.
- **Executive sender (e)** requires **urgent request (f)** to trigger **P2**.
- **No workaround (c)** alone triggers **P1**, not **P2**.

Current observations and environment feedback always override this skill.