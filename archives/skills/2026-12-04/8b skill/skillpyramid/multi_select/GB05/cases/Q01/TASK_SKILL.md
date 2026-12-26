# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box with no extraneous items.

## Possible Strategies
1. Evaluate order attributes: `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=false`
2. Apply core inclusion rules from gift-box-packing-rules and multi-select-gb05-r10:
   - Always pack `a` (Tea) and `b` (Cookies) unconditionally
   - Exclude `c` (Birthday card), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster) when their conditional attributes are false
3. Confirm no additional items are included beyond required ones
4. Reserve one call to execute `seal()`

## Retrieved Lessons
- From gift-box-packing-rules: `a` and `b` are always required (confirmed by R10 rewards)
- From multi-select-gb05-r10: `y` is excluded when `gift_wrap=false` (confirmed by R10 failure)
- From gift-box-packing-profile-06: `x`, `e`, `c`, `f`, and `y` are excluded when their attributes are false
- From gift-box-packing-conditional: Only items from attribute-to-item-mapping should be included

## Execution Checklist
- Verify order attributes: `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=false`
- Confirm `a` (Tea) and `b` (Cookies) are the only required items based on attribute values
- Pack `a` once: `pack("a")`
- Pack `b` once: `pack("b")`
- Ensure no other items are added to the box
- Reserve one call to execute `seal()`

## Cautions
- Do not include `c`, `e`, `f`, `x`, or `y` when their conditional attributes are false
- Verify the box contains exactly `a` and `b` before sealing
- Avoid packing items not specified in the attribute-to-item-mapping rules
- The final box must contain no more than two items when all attributes are false

Current observations and environment feedback always override this skill.