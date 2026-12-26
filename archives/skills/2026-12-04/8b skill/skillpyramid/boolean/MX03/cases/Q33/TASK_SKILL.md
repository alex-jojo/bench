# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating conditions in sequence: service failure with customer impact or no workaround > deadline > executive urgency.

## Possible Strategies
1. Identify facts: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)
2. Evaluate conditions in order:
   - Condition 1: `(a AND b) OR c` → P1 (service failure + customer impact, or no workaround)
   - Condition 2: `d OR (a AND c)` → P0 (deadline, or service failure + no workaround)
   - Condition 3: `(e AND f) OR (a AND b)` → P2 (executive urgency, or service failure + customer impact)
   - Default: P3 (no conditions met)

## Retrieved Lessons
- **MX-mx03-h10**: No workaround (c) triggers P1 when evaluated first, overriding executive sender (e) without urgent request (f).
- **MX-mx03-h16**: Service failure (a) directly maps to P0 if paired with no workaround (c) in Condition 2, but Condition 1 takes precedence if true.
- **condition-priority-mapping-schema**: Ordered condition evaluation ensures service failure (a) and customer impact (b) override other factors when true.

## Execution Checklist
1. **Check Condition 1**: 
   - Is there a service failure (a) AND customer impact (b)? 
   - OR is there a no workaround (c)? 
   - ✅ **Yes** → Assign **P1**
2. **Check Condition 2** (if Condition 1 is false):
   - Is there a deadline (d)? 
   - OR is there a service failure (a) AND no workaround (c)? 
   - ✅ **Yes** → Assign **P0**
3. **Check Condition 3** (if Conditions 1-2 are false):
   - Is the sender an executive (e) AND urgent request (f)? 
   - OR is there a service failure (a) AND customer impact (b)? 
   - ✅ **Yes** → Assign **P2**
4. **Default** (if all conditions are false):
   - Assign **P3**

## Cautions
- **Condition Order Matters**: Service failure (a) and customer impact (b) override executive urgency (e) when Condition 1 is true.
- **Urgency Hierarchy**: Explicit urgent requests (f) and deadlines (d) take precedence over service failures (a) only if evaluated in later conditions.
- **No Default Overrides**: P3 is only used if all conditions (a, b, c, d, e, f) are false.

Current observations and environment feedback always override this skill.