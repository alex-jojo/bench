# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift packaging based on order attributes and execute the packing sequence.

## Possible Strategies
1. Analyze order attributes to identify required items
2. Pack one unit of each required item using pack() tool
3. Seal the box using seal() tool after confirming all required items are included

## Retrieved Lessons
- Use attribute-specific rules from gift-box-packing-rules to determine item inclusion
- Confirm all required items are included before sealing
- Avoid adding unneeded items like coaster (y) unless explicitly required

## Execution Checklist
- Check birthday status: pack "c" (Birthday card)
- Check gift_wrap status: pack "e" (Decorative ribbon)
- Check first_order or member status: pack "d" (Tasting sample)
- Check first_order or gift_wrap status: pack "b" (Cookies)
- Check first_order/gift_wrap/member status: pack "a" (Tea)
- Check courier status: pack "f" (Extra cushioning pad)
- Check member status: pack "x" (Brand sticker)
- Verify box contains exactly these items before sealing

## Cautions
- Coaster (y) may require additional verification due to uncertain conditions
- Ensure no items are added beyond the explicitly required ones
- Reserve one call (seal()) for final step

Current observations and environment feedback always override this skill.