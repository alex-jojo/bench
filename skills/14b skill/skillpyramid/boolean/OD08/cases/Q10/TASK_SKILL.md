# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six structured facts (a-f) to determine the first applicable promotion, defaulting to "No promotion" if no conditions match.

## Possible Strategies
1. Check conditions in predefined order using fact combinations
2. Apply first matching condition, ignoring subsequent ones
3. Use default if all conditions fail

## Retrieved Lessons
- promotion-condition-evaluation-framework provides the hierarchical evaluation structure with explicit condition prioritization
- OD-od08-h12 demonstrates that e (store-brand item) OR f (weekend order) triggers "Free shipping"
- OD-od08-h06 shows d (subtotal ≥200) AND e (store-brand item) can trigger "Free shipping"
- OD-od08-h07 indicates d (subtotal ≥200) AND e (store-brand item) may trigger "CNY 20 off"

## Execution Checklist
1. **Check Condition 1**: Does the order include a store-brand item (e) OR was placed on weekend (f)? 
   - If true: Apply "Free shipping" (based on OD-od08-h12)
2. **Check Condition 2**: Is membership status "Member" (b) AND order placed via app (c)?
   - If true: Apply "CNY 20 off" (based on OD-od08-h01)
3. **Check Condition 3**: Is merchandise subtotal ≥ CNY 200 (d) AND includes store-brand item (e)?
   - If true: Apply "Free shipping" (based on OD-od08-h06)
4. **Default**: If all conditions fail, apply "No promotion"

## Cautions
- Condition order is critical - earlier conditions override later ones
- Must ensure each of the six facts (a-f) is used exactly once across conditions
- When multiple conditions could apply, the first true condition in the sequence determines the promotion
- The exact condition order is not explicitly provided but inferred from historical examples

Current observations and environment feedback always override this skill.