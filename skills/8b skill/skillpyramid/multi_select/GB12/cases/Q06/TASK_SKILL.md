# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (gift_wrap and member status) using fixed packing rules to ensure exactly one unit of each required item is included before sealing.

## Possible Strategies
1. Analyze order attributes: gift_wrap=true, member=true, birthday=false, first_order=false, courier=false
2. Apply rule-based inclusion criteria from the gift-box-packing-rules:
   - Always include: 
     - x (Brand sticker) when member=true (✓)
     - y (Coaster) when member=true (✓)
   - Conditional inclusions:
     - a (Tea) when member=true (✓)
     - b (Cookies) when member=true (✓)
     - d (Tasting sample) when gift_wrap=true (✓)
     - e (Decorative ribbon) when gift_wrap=true (✓)
   - Exclude:
     - f (Extra cushioning pad) when courier=false (✗)
     - c (Birthday card) when birthday=false (✗)

## Retrieved Lessons
- Always include brand sticker (x) and coaster (y) for members
- Tea (a) and cookies (b) are required for members
- Tasting sample (d) and ribbon (e) are required for gift wrapping
- Extra cushioning (f) and birthday card (c) are conditional based on other attributes

## Execution Checklist
- Confirm member=true and gift_wrap=true in order attributes
- Pack exactly one unit of each required item:
  - pack(a)
  - pack(b)
  - pack(d)
  - pack(e)
  - pack(x)
  - pack(y)
- Verify box contains only these items
- Call seal() when box contains exactly these items

## Cautions
- Do not include extra cushioning (f) when courier=false
- Exclude birthday card (c) when birthday=false
- Ensure no additional items are packed
- Reserve one call to seal the box

Current observations and environment feedback always override this skill.