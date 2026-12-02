# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on ordered conditions using the six facts (a, b, c, d, e, f) and apply the first true condition's corresponding promotion. Default to "No promotion" if none apply.

## Possible Strategies
1. Evaluate conditions in sequence using the shared condition evaluation logic.
2. Check for store-brand item (e) first, then Saturday (f), then subtotal ≥ CNY 200 (d).
3. Map the first true condition to its promotion: e → "Free shipping", f → "Double points", d → "Double points".

## Retrieved Lessons
- **od-od06-h15**: Conditions are evaluated in priority order (e → f → d). Store-brand item (e) takes precedence.
- **od-od06-h20**: "Free shipping" applies when app-based (c) and store-brand (e) are true, but this order used Website (c is false).
- **od-od06-h03**: Store-brand item (e) as a priority condition ensures "Free shipping" if true.

## Execution Checklist
1. **Check store-brand item (e)**: True → Apply "Free shipping".
2. **If e is false**, check **Saturday (f)**: True → Apply "Double points".
3. **If f is false**, check **subtotal ≥ CNY 200 (d)**: True → Apply "Double points".
4. **If all false**, default to "No promotion".

## Cautions
- Conditions must be evaluated in exact order (e → f → d).
- "CNY 20 off" is explicitly excluded per feedback.
- Default to "No promotion" only if all conditions fail.
- Ensure facts a-f are used exactly once across conditions.

Current observations and environment feedback always override this skill.