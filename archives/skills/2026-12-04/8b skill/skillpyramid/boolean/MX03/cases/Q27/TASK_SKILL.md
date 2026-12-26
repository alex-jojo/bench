# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, deadlines, and sender authority.

## Possible Strategies
Evaluate three ordered conditions:
1. **Condition 1**: `(a AND b) OR c` → P1 (service failure + customer impact, or no workaround)
2. **Condition 2**: `d` → P0 (deadline)
3. **Condition 3**: `e AND f` → P2 (executive + urgent request)
Default: P3 (no conditions met)

## Retrieved Lessons
- **MX-mx03-h10**: No workaround (c) triggers P1, even with service failure (a) and customer impact (b).
- **MX-mx03-h16**: Service failure (a) alone triggers P0 if no other conditions override.
- **condition-priority-mapping-schema**: Ordered condition evaluation ensures earlier conditions override later ones.

## Execution Checklist
1. **Identify facts**:
   - **a**: Service failure (true)
   - **b**: Customer business affected (true)
   - **c**: No workaround (true)
   - **d**: Deadline (true)
   - **e**: Sender is executive (true)
   - **f**: Explicit urgent request (false)

2. **Evaluate conditions in order**:
   - **Condition 1**: `(a AND b) OR c` → `(true AND true) OR true` → **true**. Assign **P1**.
   - **Condition 2**: `d` → **true** (deadline), but **Condition 1** is evaluated first and takes precedence.
   - **Condition 3**: `e AND f` → `true AND false` → **false**.

3. **Apply priority mapping**:
   - **Condition 1** is true → **P1**.

## Cautions
- **Strict condition order**: Earlier conditions override later ones (e.g., Condition 1 > Condition 2).
- **Deadline (d)** only elevates priority if earlier conditions are false.
- **Executive sender (e)** alone does not justify P2 without an urgent request (f).

Current observations and environment feedback always override this skill.