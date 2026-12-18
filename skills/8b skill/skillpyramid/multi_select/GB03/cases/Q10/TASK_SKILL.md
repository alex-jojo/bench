# Conditional Gift Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Analyze order attributes: birthday=true, courier=true, member=true, gift_wrap=false, first_order=false
2. Apply conditional rules from historical records to identify required items:
   - **a (Tea)**: Required due to `member` being true (confirmed in R07 and R09)
   - **b (Cookies)**: Required due to `first_order` being false (confirmed in R07)
   - **c (Birthday card)**: Required due to `birthday` being true (confirmed in R13)
   - **f (Extra cushioning pad)**: Required due to `courier` being true (confirmed in R09 and R12)
3. Pack exactly one unit of each required item
4. Seal the box with no extra items

## Retrieved Lessons
- **a (Tea)**: Required when `member` is true (R07, R09)
- **b (Cookies)**: Required when `first_order` is false (R07)
- **c (Birthday card)**: Required when `birthday` is true (R13)
- **f (Extra cushioning pad)**: Required when `courier` is true (R09, R12)
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false
- **x (Brand sticker)** and **y (Coaster)**: No evidence of requirement in this profile

## Execution Checklist
- **Check order attributes**: birthday=true, courier=true, member=true, gift_wrap=false, first_order=false
- **Pack item a (Tea)** using `pack("a")`
- **Pack item b (Cookies)** using `pack("b")`
- **Pack item c (Birthday card)** using `pack("c")`
- **Pack item f (Extra cushioning pad)** using `pack("f")`
- **Verify box contains exactly**: ["a", "b", "c", "f"]
- **Call seal()** when box contains exactly one unit of each required item and no others

## Cautions
- Do not include items not explicitly required by the current profile
- Ensure exactly one unit of each required item is packed
- Verify no extra items are included before sealing
- This skill assumes the fixed policy rules from historical records; adjustments may be needed for different attribute combinations