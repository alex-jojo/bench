# Gift Box Conditional Packing Protocol

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (gift_wrap, member, courier) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate order attributes: gift_wrap=true, member=true, courier=true, birthday=false, first_order=false
2. Apply conditional rules from retrieved skills:
   - Use `conditional-item-inclusion` for base item selection
   - Apply `multi-select-gb02-r05` courier-specific rule for extra cushioning pad (f)
3. Pack exactly one unit of each required item
4. Seal the box with no extraneous items

## Retrieved Lessons
- From `conditional-item-inclusion`: 
  - Gift wrap requires decorative ribbon (e)
  - Member status requires tea (a) and cookies (b)
- From `multi-select-gb02-r05`: 
  - Courier delivery requires extra cushioning pad (f)
- From `multi-select-gb02-r04`: 
  - First_order and gift_wrap combination requires tasting sample (d), but first_order is false here

## Execution Checklist
1. Verify order attributes: gift_wrap=true, member=true, courier=true
2. Pack required items in any order:
   - pack("a") - Tea (member=true)
   - pack("b") - Cookies (member=true)
   - pack("e") - Decorative ribbon (gift_wrap=true)
   - pack("f") - Extra cushioning pad (courier=true)
3. Confirm box contains exactly: ["a", "b", "e", "f"]
4. Call seal() when box status is open and contains no extraneous items

## Cautions
- Do not include birthday card (c) or tasting sample (d) as birthday=false and first_order=false
- Avoid adding brand sticker (x) or coaster (y) as they are never required
- Ensure exactly one unit of each required item is packed before sealing
- Verify no extra items are present in the box before finalizing

Current observations and environment feedback always override this skill.