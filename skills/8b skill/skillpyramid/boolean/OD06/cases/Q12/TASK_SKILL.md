# Promotion Selection from Order Details

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three conditions in sequence using the six facts (a-f) and applying the first true condition's label or defaulting to "No promotion" if none apply.

## Possible Strategies
1. Check if the customer is a first-time order (a) and membership status (b) for "Double points".
2. Verify order placement channel (c) and subtotal threshold (d) for "CNY 20 off".
3. Check for store-brand items (e) or weekend placement (f) for "Free shipping".
4. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- When a member (b) and subtotal ≥200 (d) are true, the promotion is likely "Double points" or "Free shipping" depending on condition priority.
- If a (no prior orders) is true, prioritize promotions tied to a over d.
- When multiple conditions (d, e, f) are true, the promotion depends on the evaluation order. Conditions e or f may take precedence over d.

## Execution Checklist
- **Check Membership**: Confirm membership status (b) is "Member" (false in this case).
- **Check Order Channel**: Verify order was placed through the app (c) is true.
- **Check Subtotal**: Confirm subtotal is ≥200 (d) is false (86 CNY).
- **Check Store-Brand**: Confirm order includes store-brand items (e) is false (third-party only).
- **Check Weekend**: Confirm order was placed on Saturday (f) is true.
- **Evaluate Conditions**: 
  - First condition: (a AND b) → "Double points" (a is false, so false).
  - Second condition: (c AND d) → "CNY 20 off" (d is false, so false).
  - Third condition: (e OR f) → "Free shipping" (f is true, so true).
- **Apply Promotion**: Since (e OR f) is true, apply "Free shipping".

## Cautions
- The exact condition order is not explicitly defined in the task structure. Assume conditions are evaluated in the sequence a → b → c → d → e → f as specified in the shared task structure.
- Feedback semantics require careful handling of correct/incorrect submission outcomes. "Free shipping" is ruled out if conditions e or f are false, but here f is true.

Current observations and environment feedback always override this skill.