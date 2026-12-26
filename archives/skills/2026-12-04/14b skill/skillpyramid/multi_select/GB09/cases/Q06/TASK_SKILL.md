# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for members requesting gift wrapping, following the store's fixed packing policy that evaluates item requirements based on order attributes.

## Possible Strategies
Determine required items by evaluating shelf candidates against order attributes (member, gift_wrap), pack each once, and seal when complete. Use historical patterns to infer item requirements for member+gift_wrap combinations.

## Retrieved Lessons
- **multi-select-gb09-r19**: When gift_wrap is true, decorative ribbon (e) may be required (observed failure in R19 due to missing e).
- **multi-select-gb09-r20**: When gift_wrap is true, items a (Tea) and b (Cookies) are required if first_order is true, but this does not apply here (first_order is false).
- **multi-select-gb09-r09**: Courier delivery (not applicable here) may influence cushioning pad (f), but gift_wrap=true suggests different requirements.
- **multi-select-gb09-r16**: First_order=true triggers a and b, but this is false here; member=true may not directly affect these items.

## Execution Checklist
1. **Evaluate item requirements**:
   - **e (Decorative ribbon)**: Required when gift_wrap=true (inferred from R19's failure due to missing e).
   - **a (Tea), b (Cookies)**: Not required (first_order=false; no evidence of member-specific requirements for these items).
   - **c (Birthday card), d (Tasting sample), f (Cushioning pad), x (Brand sticker), y (Coaster)**: No evidence of requirement under current attributes (member=true, gift_wrap=true).

2. **Pack required items**:
   - Use `pack("e")` to include decorative ribbon (e).

3. **Avoid unneeded items**:
   - Do not pack any items other than e (no evidence supports inclusion of others under current attributes).

4. **Seal the box**:
   - Confirm the box contains exactly one unit of e and no other items.

## Cautions
- **Attribute-specific rules**: Do not assume item requirements from other profiles (e.g., courier=true, first_order=true).
- **Single-example limitations**: Inferences about e (decorative ribbon) are based on one failure case (R19); additional data may refine this.
- **Member-specific logic**: No direct evidence links member=true to specific items beyond potential gift_wrap-related requirements.
- **Avoid overpacking**: Extra items (e.g., a, b, f) may lead to task failure even if they were required in other profiles.

Current observations and environment feedback always override this skill.