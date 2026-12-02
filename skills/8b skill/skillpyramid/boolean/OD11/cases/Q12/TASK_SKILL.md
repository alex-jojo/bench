# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on ordered condition evaluation and fact matching.

## Possible Strategies
Evaluate conditions in priority order (a > b > c > d > e > f). Apply the first true condition's mapped promotion. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **od-od11-h13**: "No promotion" applies when all conditions are unmet.
- **condition-order-prioritization-schema**: Use fixed condition order and promotion mapping.
- **od-od11-h18**: App-channel (c) and store-brand (e) combination prioritizes "Double points".
- **od-od11-h07**: Weekend (f) with store-brand (e) triggers "Free shipping".

## Execution Checklist
1. **Check order facts**: 
   - `a` (first order): false (prior orders = 2)
   - `b` (member): false (regular customer)
   - `c` (app): true
   - `d` (subtotal ≥200): false (86 CNY)
   - `e` (store-brand): false (third-party only)
   - `f` (weekend): true (Saturday)
2. **Evaluate conditions in order**:
   - `a` is false → proceed to next condition
   - `b` is false → proceed to next condition
   - `c` is true → apply mapped promotion for app-channel
3. **Select promotion**:
   - If `c` (app) is true and no conflicting conditions (e.g., `e`), apply "Free shipping" as default for app-channel
   - If `f` (weekend) is true but `e` is false, "Free shipping" does not apply
4. **Verify conditions**:
   - Confirm `c` is true and no higher-priority conditions are true
   - Ensure "No promotion" is not selected unless all conditions are false

## Cautions
- Conditions must be evaluated in exact priority order (a > b > c > d > e > f)
- "Free shipping" requires explicit mapping for app-channel (`c`) or weekend/store-brand combination (`e` and `f`)
- Default to "No promotion" only if all conditions are false
- Conflicts between conditions (e.g., `c` and `d`) must be resolved by priority order