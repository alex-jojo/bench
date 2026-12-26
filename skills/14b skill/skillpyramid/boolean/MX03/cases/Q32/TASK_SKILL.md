# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a three-tiered condition evaluation based on organizational policy.

## Possible Strategies
1. Check for service failure + business impact (P0)
2. Check for no workaround + deadline (P1)
3. Check for executive sender or urgent request (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- **priority-evaluation-framework** provides the three-tiered condition evaluation structure
- **MX-mx03-h05** clarifies that no workaround (c) or deadline (d) alone may trigger P1
- **MX-mx03-h12** indicates executive urgency (e + f) can override standard conditions
- **MX-mx03-h03** confirms e + f combination maps to P0 in some cases
- **MX-mx03-h06** shows deadlines with e/f trigger P1, not P2
- **MX-mx03-h07** highlights default P3 when conditions aren't met

## Execution Checklist
1. **Check Condition 1 (P0):** 
   - Is there a service failure (a) AND business impact (b)?
   - In this case: a = false (service normal), b = true → Condition 1 not met

2. **Check Condition 2 (P1):** 
   - Is there no workaround (c) AND a deadline (d)?
   - In this case: c = false (workaround available), d = true → Condition 2 not met

3. **Check Condition 3 (P2):** 
   - Is sender an executive (e) OR explicit urgency request (f)?
   - In this case: e = true (COO), f = true → Condition 3 met

4. **Default (P3):** 
   - Only if all conditions 1-3 are false

## Cautions
- Strictly follow evaluation order: P0 → P1 → P2 → P3
- Deadline proximity alone doesn't override condition hierarchy
- Executive urgency (e + f) may override standard conditions in some policies
- Verify if service failure (a) is explicitly reported before assigning P0
- Workaround availability (c) directly affects P1 eligibility

Current observations and environment feedback always override this skill.