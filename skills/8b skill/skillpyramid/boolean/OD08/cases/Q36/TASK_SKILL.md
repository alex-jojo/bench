# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions and feedback, prioritizing the first true condition.

## Possible Strategies
1. Evaluate the order facts to identify true conditions.
2. Check which conditions are met first, using the first true condition's promotion.
3. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- Feedback rules out "Double points" as an incorrect label.
- The merchandise subtotal (218 CNY) meets condition d (≥200), suggesting "CNY 20 off" is a strong candidate.
- The presence of a store-brand item (e) and app placement (c) may influence conditions, but the subtotal threshold (d) is prioritized in feedback.

## Execution Checklist
1. **Check Membership and App Usage**: Confirm "Member" (b) and app placement (c) are true.
2. **Evaluate Subtotal**: Verify the subtotal (218 CNY) meets d (≥200).
3. **Check Store-Brand Item**: Confirm e (store-brand item) is true.
4. **Determine Condition Order**: Prioritize conditions involving subtotal (d) over others, as feedback aligns with "CNY 20 off".
5. **Apply Promotion**: Select "CNY 20 off" if d is the first true condition; default to "No promotion" if none apply.

## Cautions
- Feedback overrides prior analysis; always verify current observation.
- Ensure condition order aligns with the store's promotion rules.
- The presence of multiple true facts (b, c, d, e) requires careful prioritization based on the first true condition.

Current observations and environment feedback always override this skill.