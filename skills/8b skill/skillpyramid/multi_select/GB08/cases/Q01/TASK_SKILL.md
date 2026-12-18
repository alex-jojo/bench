# Gift Box Packing Policy for No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift boxing when no profile flags (birthday, member, first_order, gift_wrap, courier) are active, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Analyze shelf items against current order attributes (all false)
2. Identify required items based on policy rules:
   - Always pack **a (Tea)** 
   - Pack **b (Cookies)** when `gift_wrap` is false
   - Never pack **c (Birthday card)**, **d (Tasting sample)**, **e (Decorative ribbon)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, or **y (Coaster)** when all attributes are false
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- From **multi-select-gb08-r10**: 
  - **a (Tea)** is always required
  - **b (Cookies)** is required when `gift_wrap` is false
  - **c (Birthday card)**, **d (Tasting sample)**, **e (Decorative ribbon)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, and **y (Coaster)** are never required when all attributes are false

## Execution Checklist
1. **Check current attributes**: All flags are false (`birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=false`)
2. **Pack required items**:
   - Call `pack("a")` for Tea (always required)
   - Call `pack("b")` for Cookies (required when gift_wrap is false)
3. **Verify box contents**:
   - Ensure exactly one unit of **a** and **b** are present
   - No other items should be in the box
4. **Seal the box**:
   - Call `seal()` only when the box contains exactly **a** and **b**

## Cautions
- This policy assumes no active profile flags
- If any attribute changes (e.g., `gift_wrap=true`), update the required items accordingly
- Never pack items not explicitly required by the current attribute state
- Reserve one call to seal the box after confirming correct contents

Current observations and environment feedback always override this skill.