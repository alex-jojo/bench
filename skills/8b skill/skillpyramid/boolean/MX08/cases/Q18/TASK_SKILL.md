# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and sender authority using ordered condition evaluation.

## Possible Strategies
1. Identify service failure (a), business impact (b), deadline (d), sender authority (e), and urgent request (f)
2. Check for workaround availability (c)
3. Apply priority rules in order of condition precedence

## Retrieved Lessons
- **Condition 1**: (a AND b) OR c → Assign **P0** (service failure, customer impact, or no workaround)
- **Condition 2**: (b AND c) OR d → Assign **P1** (deadline or business impact with no workaround)
- **Condition 3**: e OR f → Assign **P2** (executive sender or urgent request)
- **Default**: P3 (no conditions met)

## Execution Checklist
1. **Check Condition 1**: 
   - Is there a service failure (a)? ✅ Yes ("internal processing service has failed")
   - Is there customer impact (b)? ✅ Yes ("customer's work is blocked")
   - Is there no workaround (c)? ❌ No ("workaround is available")
   - **Result**: (True AND True) OR False → **True** → Assign **P0**

2. **Verify Overrides**: 
   - Deadline (d) is present but Condition 1 already triggered P0
   - Sender is not executive (e) and no urgent request (f)

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Deadline (d) and business impact (b) have overlapping influence
- Workaround availability (c) only matters when business impact (b) is present
- Always confirm the first true condition determines the priority

Current observations and environment feedback always override this skill.