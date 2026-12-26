# Email Priority Hierarchy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a strict hierarchical evaluation of service status, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if (a AND b AND c) → P0
2. Check if (b AND e) → P1
3. Check if (c AND f) → P2
4. Check if (d AND e) → P1
5. Check if f → P0
6. Default to P3 if no conditions are met

## Retrieved Lessons
- **email-priority-determination-via-condition-hierarchy**: Priority is determined by sequential condition evaluation where the first true condition dictates the outcome.
- **MX-mx12-h02**: A deadline (d) alone does not elevate priority to P2 unless combined with service failure (a) or customer impact (b).
- **MX-mx12-h14**: A deadline (d) and executive sender (e) without service failure (a) or urgency request (f) does not guarantee P0.

## Execution Checklist
1. **Check condition a (service failure):**
   - If true, check condition b (customer impact):
     - If true, check condition c (workaround availability):
       - If true, assign **P0** (service failure + impact + workaround).
       - If false, assign **P1** (service failure + impact + no workaround).
     - If false, check condition f (urgent request):
       - If true, assign **P2** (workaround + urgent request).
2. **If no conditions matched above:**
   - Check condition d (deadline):
     - If true, check condition e (executive sender):
       - If true, assign **P1** (deadline + executive).
       - If false, check condition f (urgent request):
         - If true, assign **P0** (urgent request).
3. **If no conditions matched:**
   - Assign **P3** (default).

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).
- Overrides depend on explicit policy (e.g., urgency requests (f) may override deadlines (d) under certain conditions).
- Lower-priority conditions (e.g., deadlines or sender role) cannot override higher-priority conditions (e.g., service failure + impact) once a condition is matched.

Current observations and environment feedback always override this skill.