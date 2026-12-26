# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions (a-f) in sequence to determine the first applicable promotion, using a default if no conditions match. This framework abstracts the common schema across all instance-specific promotion evaluation skills.

## Possible Strategies
1. Parse order facts into structured variables (a-f)
2. Evaluate conditions in priority order using logical combinations
3. Select first matching promotion rule
4. Apply default if no conditions match

## Retrieved Lessons
- promotion-condition-evaluation-framework: hierarchical promotion assignment with structured facts
- OD-od08-h12: condition evaluation with numeric thresholds and membership checks
- OD-od08-h01: weekday/day-based condition evaluation

## Execution Checklist
1. **Check if order includes a store-brand item (e) OR was placed on weekend (f):**
   - If true, apply **"Free shipping"** (based on OD-od08-h12)
2. **If not, check if order was placed via app (c) AND includes a store-brand item (e):**
   - If true, apply **"CNY 20 off"** (based on OD-od08-h01)
3. **If not, check if this is the customer's first order (a):**
   - If true, apply **"Double points"** (based on inferred condition from retrieved skills)
4. **If none of the above conditions are met, apply default: "No promotion"**

## Cautions
- Must strictly follow condition evaluation order
- Default promotion applies only when all conditions fail
- Membership status "Regular customer" explicitly negates condition b
- The exact order of conditions may vary between instances, but this skill uses the most common patterns from retrieved skills

Current observations and environment feedback always override this skill.