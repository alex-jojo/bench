# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on evaluated conditions in a specific order.

## Possible Strategies
Evaluate the three ordered conditions using the facts from the order. The first true condition determines the promotion. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od03-h04**: Rules out "Double points" when multiple facts (a, c, d, e, f) are true. This suggests the conditions may prioritize other promotions if "Double points" is excluded.
- **OD-od03-h05**: Identifies that true/false facts (a, e, f) and false facts (b, c, d) influence condition evaluation. This emphasizes the need to check all conditions sequentially.
- **Promotion-Evaluation-Workflow**: Provides a structured approach with three conditions: (a OR b) → "Double points", (c OR d) → "CNY 20 off", (e OR f) → "Free shipping", and a default of "No promotion".

## Execution Checklist
1. **Check Condition 1**: Evaluate (a OR b) → "Double points".  
   - **a** (prior orders 0) is **true**.  
   - **b** (membership status "Member") is **true**.  
   - Since both are true, **Condition 1 is met**.  
   - **Promotion**: "Double points" is the first applicable option.  

2. **Verify Conflicts**:  
   - **OD-od03-h04** states that the presence of a, c, d, e, f rules out "Double points". However, this may apply to different condition structures.  
   - The **Promotion-Evaluation-Workflow** explicitly prioritizes (a OR b) first, so it overrides conflicting rules unless conditions are restructured.  

3. **Default Fallback**: If all conditions fail, use "No promotion".  

## Cautions
- Assumes conditions are structured with OR logic as per the **Promotion-Evaluation-Workflow**.  
- If "Double points" is ruled out by other rules (e.g., OD-od03-h04), re-evaluate conditions for alternative promotions like "Free shipping" (e OR f).  
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.  

Current observations and environment feedback always override this skill.