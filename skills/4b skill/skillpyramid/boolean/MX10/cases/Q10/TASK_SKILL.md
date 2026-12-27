# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email by sequentially checking predefined conditions. The priority is assigned based on the first true condition, with a default priority if none are met.

## Possible Strategies
1. Evaluate the email against the conditions in order: a (service failure) → c (no workaround) → b (customer affected) → d (deadline) → e (executive sender) → f (urgent request).
2. Assign priority based on the first true condition or default (P3).

## Retrieved Lessons
- **EmailPriorityEvaluator**: Evaluates conditions in sequence (a → c → b → d → e → f) and assigns priority based on the first true condition.
- **MX-mx10-h19**: If a (service failure) is true, priority is P0. However, in this case, a is false.
- **MX-mx10-h18**: Handles service failure and customer impact scenarios, but not directly applicable here.

## Execution Checklist
1. **Check condition a (service failure)**: 
   - If true, assign **P0**.
   - Else, proceed to condition c.
2. **Check condition c (no workaround)**: 
   - If true, assign **P2**.
   - Else, proceed to condition b.
3. **Check condition b (customer affected)**: 
   - If true, assign **P1**.
   - Else, proceed to condition d.
4. **Check condition d (deadline)**: 
   - If true, assign **P0**.
   - Else, proceed to condition e.
5. **Check condition e (executive sender)**: 
   - If true, assign **P2**.
   - Else, proceed to condition f.
6. **Check condition f (urgent request)**: 
   - If true, assign **P0**.
   - Else, assign default **P3**.

## Cautions
- Conditions must be evaluated in strict order (a → c → b → d → e → f).
- Default (P3) applies only if all conditions are false.
- The priority is determined by the first true condition, not subsequent ones.
- The email's content must be analyzed for explicit statements about service failure, customer impact, deadlines, and urgent requests.