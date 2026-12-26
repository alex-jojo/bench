# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority levels (P0-P3) based on a hierarchical evaluation of conditions: service failure + business impact → P0; no workaround + deadline → P1; executive sender or urgent request → P2; default to P3.

## Possible Strategies
1. Check for service failure (a) and business impact (b) to trigger P0.
2. If not P0, check for no workaround (c) and deadline (d) to trigger P1.
3. If not P0/P1, check for executive sender (e) or urgent request (f) to trigger P2.
4. Default to P3 if none apply.

## Retrieved Lessons
- **priority-evaluation-framework**: Conditions must be evaluated in strict sequence; later conditions do not override earlier ones. A deadline (d) alone does not trigger P1 unless paired with no workaround (c). Executive sender (e) or urgency request (f) alone triggers P2 only if Conditions 1 and 2 are false.
- **MX-mx03-h12**: Emails from executives (e) with explicit urgency (f) should be prioritized as P0, but if f is false, e alone triggers P2.
- **MX-mx03-h05**: P1 is triggered if c or d is true, but only if Conditions 1 and 2 are false.

## Execution Checklist
1. **Check Condition 1 (P0):** 
   - Is a (service failure) true? 
   - Is b (business impact) true? 
   - If both are true, assign **P0**.

2. **Check Condition 2 (P1):** 
   - If Condition 1 is false, is c (no workaround) true? 
   - Is d (deadline) true? 
   - If both are true, assign **P1**.

3. **Check Condition 3 (P2):** 
   - If Conditions 1-2 are false, is e (executive sender) true? 
   - Is f (urgent request) true? 
   - If either is true, assign **P2**.

4. **Default (P3):** 
   - If none of the above conditions are met, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order; later conditions do not override earlier ones.
- A deadline (d) alone does not trigger P1 without no-workaround (c).
- Executive sender (e) or urgency request (f) alone triggers P2 only if Conditions 1 and 2 are false.
- The presence of e (executive) without f (urgent request) still triggers P2, but not P0.

Current observations and environment feedback always override this skill.