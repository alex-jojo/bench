# Gift Box Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with `birthday=true` and `first_order=true`, then seal the box according to the store's fixed policy.

## Possible Strategies
1. Pack required items based on attribute-driven rules from the canonical gift-box-packing-rules
2. Verify item inclusion against observed order conditions
3. Reserve one call to seal the box after confirming all required items are included

## Retrieved Lessons
- **Birthday card (c)**: Required when `birthday=true` (explicit rule)
- **Tasting sample (d)**: Required when `first_order=true` (explicit rule)
- **Cookies (b)**: Required when `first_order=true` (explicit rule)
- **Tea (a)**: Required when `first_order=true` (explicit rule)
- **Decorative ribbon (e)**: Not required when `gift_wrap=false` (explicit rule)
- **Extra cushioning (f)**: Not required when `courier=false` (explicit rule)
- **Brand sticker (x)**: Not required when `member=false` (explicit rule)
- **Coaster (y)**: Not included in this specific combination (no triggering attribute)

## Execution Checklist
- Pack item 'c' (Birthday card) - Required by birthday=true
- Pack item 'd' (Tasting sample) - Required by first_order=true
- Pack item 'b' (Cookies) - Required by first_order=true
- Pack item 'a' (Tea) - Required by first_order=true
- Seal() - Only after confirming exactly these four items (no extras)

## Cautions
- Do not include coaster (y) unless explicitly required by attribute combinations
- Verify all items are packed exactly once (no duplicates)
- Reserve at least one call for sealing (total calls used: 5)
- Current attributes (birthday=true, first_order=true) uniquely determine this item set

Current observations and environment feedback always override this skill.