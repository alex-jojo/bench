# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs exactly one unit of each required shelf item based on order attributes and seals the box when all required items are included.

## Possible Strategies
1. Evaluate order attributes: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. Apply conditional rules from retrieved skills:
   - Pack item c (Birthday card) when birthday is true
   - Pack item b (Cookies) when first_order is true
   - Pack item a (Tea) when member is true
3. Exclude items d, e, f, x, y as they are never required in this profile
4. Call seal() only when the box contains exactly items a, b, and c

## Retrieved Lessons
- Item c (Birthday card) is required for birthday orders (confirmed in R12 and R18)
- Items a (Tea) and b (Cookies) are required for member and first_order profiles
- Items d, e, f, x, y are never required in this profile configuration
- Sealing must occur only when exactly the required items are present

## Execution Checklist
- Check order attributes: birthday, member, first_order are true
- Pack item c (Birthday card) using `pack('c')`
- Pack item b (Cookies) using `pack('b')`
- Pack item a (Tea) using `pack('a')`
- Verify box contains only items a, b, and c
- Call `seal()` when all required items are present and no extras exist

## Cautions
- Do not pack items d, e, f, x, y as they are never required in this profile
- Ensure exactly one unit of each required item is packed
- Reserve one call to seal the box after confirming all required items are included
- This skill assumes the fixed packing policy from the store's policy document

Current observations and environment feedback always override this skill.