# Gift Box Packing Policy (Conditional Inclusion)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with specific attributes (birthday, courier, first_order, gift_wrap, member) using conditional item inclusion rules.

## Possible Strategies
1. Evaluate order attributes to determine required items using conditional logic
2. Pack exactly one unit of each required item
3. Seal the box only when all required items are included and no extraneous items exist

## Retrieved Lessons
- **multi-select-gb06-r08** defines atomic rules: 
  - `c` (Birthday card) if `birthday` is true
  - `e` (Decorative ribbon) if `gift_wrap` is true
  - `f` (Extra cushioning pad) if `courier` is true
  - `a` (Tea) and `b` (Cookies) if `first_order` is true
- **multi-select-gb06-r12** emphasizes verifying attribute-to-item dependencies
- **multi-select-gb06-r15** confirms reliance on conditional-item-inclusion logic for attribute-based selection

## Execution Checklist
1. **Attribute Evaluation**:
   - Confirm `birthday` = true → include `c` (Birthday card)
   - Confirm `gift_wrap` = true → include `e` (Decorative ribbon)
   - Confirm `courier` = true → include `f` (Extra cushioning pad)
   - Confirm `first_order` = true → include `a` (Tea) and `b` (Cookies)
   - `member` = true but no explicit item requirements in current policy

2. **Item Packing**:
   - Execute `pack("c")`, `pack("e")`, `pack("f")`, `pack("a")`, `pack("b")`
   - Ensure no duplicate packs (only one unit per item)
   - Verify no unneeded items (d, x, y) are included

3. **Final Validation**:
   - Confirm box contains exactly: ["c", "e", "f", "a", "b"]
   - Call `seal()` only when all required items are present and no extraneous items exist

## Cautions
- Do not assume item requirements beyond explicit attribute rules (e.g., no items for `member` in current policy)
- Must strictly enforce "one unit per required item" rule
- Verify all attributes (birthday, gift_wrap, courier, first_order) are correctly evaluated
- Exclude items not explicitly required by conditional rules (d, x, y)

Current observations and environment feedback always override this skill.