# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender urgency according to organizational policies.

## Possible Strategies
Evaluate three ordered conditions:
1. **Service failure (a)**: If true → P0
2. **Customer business affected (b)**: If true → P0
3. **Deadline (d) AND no workaround (c) AND executive sender (e) AND urgent request (f)**: If true → P1
Default: P3 if all conditions are false

## Retrieved Lessons
- **Deadline (d) overrides urgent requests (f)** when present (MX-mx10-h02)
- **Service failures (a) always trigger P0** regardless of other factors (MX-mx10-h04)
- **Customer impact (b) and no workaround (c)** together trigger P0 (MX-mx10-h03)
- **Executive senders (e) and deadlines (d)** elevate priority but do not override service failures (MX-mx10-h09)

## Execution Checklist
1. **Identify facts**:
   - a: Service failure? (Internal service is running normally → **false**)
   - b: Customer business affected? (Customer work is blocked → **true**)
   - c: No workaround available? (Workaround exists → **false**)
   - d: Deadline specified? (Delivery by 09:00 Nov 10 → **true**)
   - e: Sender is executive? (Project Specialist → **false**)
   - f: Urgent action requested? (Follow usual schedule → **false**)

2. **Evaluate conditions in order**:
   - **Condition 1 (a)**: false → skip
   - **Condition 2 (b)**: true → **P0** (customer impact triggers highest priority)
   - **Condition 3 (c AND d AND e AND f)**: false (c is false) → skip

3. **Apply priority**:
   - First true condition is **b (customer impact)** → **P0**

## Cautions
- Always prioritize **service failures (a)** over other factors
- **Deadline (d)** and **executive sender (e)** are secondary conditions
- **P3** only applies when all three conditions are false
- Verify facts carefully: "workaround available" = **c is false**, "follow usual schedule" = **f is false**

Current observations and environment feedback always override this skill.