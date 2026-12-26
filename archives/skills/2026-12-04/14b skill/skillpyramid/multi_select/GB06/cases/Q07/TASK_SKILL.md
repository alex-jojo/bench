# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with conditional item inclusion rules based on attributes like birthday, gift wrap, and membership status.

## Possible Strategies
Use attribute-based conditional logic to determine required items:
- Include `c` (Birthday card) if `birthday` is true
- Include `e` (Decorative ribbon) if `gift_wrap` is true
- Include `f` (Extra cushioning pad) if `courier` is true
- Include `a` (Tea) and `b` (Cookies) if `first_order` is true
- Exclude all other items unless explicitly required by attribute combinations

## Retrieved Lessons
- Conditional logic from multi-select-gb06-r08 defines atomic rules for item inclusion based on single attributes
- Verification from multi-select-gb06-r12 emphasizes confirming items match conditional rules
- Execution flow from multi-select-gb06-r15 ensures exactly one unit of each required item is packed

## Execution Checklist
1. Confirm order attributes: `birthday`=true, `gift_wrap`=true, `member`=true, `courier`=false, `first_order`=false
2. Apply conditional rules:
   - Include `c` (Birthday card) due to `birthday`=true
   - Include `e` (Decorative ribbon) due to `gift_wrap`=true
   - Exclude `f` (Extra cushioning pad) since `courier`=false
   - Exclude `a`/`b` since `first_order`=false
   - Exclude all other items (d, x, y) as they are not conditionally required
3. Pack each required item using `pack(item)` calls
4. Seal the box only when exactly one unit of each required item (c and e) is present

## Cautions
- Never include items not explicitly required by conditional rules (e.g., d, x, y)
- Verify `gift_wrap` status before including decorative ribbon (e)
- Confirm `courier` status before including extra cushioning pad (f)
- Do not assume membership status affects item inclusion unless explicitly defined

Current observations and environment feedback always override this skill.