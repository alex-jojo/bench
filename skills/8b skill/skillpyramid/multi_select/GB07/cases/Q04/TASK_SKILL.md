# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box by evaluating order attributes and applying conditional rules to include/exclude items.

## Possible Strategies
1. Evaluate order attributes: birthday=true, member=true, gift_wrap=false, courier=false, first_order=false
2. Apply conditional rules from historical patterns:
   - Include 'a' (Tea) and 'b' (Cookies) when member=true
   - Include 'c' (Birthday card) when birthday=true
   - Always include 'f' (Extra cushioning pad)
   - Exclude 'e' (Decorative ribbon) when gift_wrap=false
   - Exclude 'y' (Coaster) when no explicit rule applies
3. Pack exactly one unit of each required item
4. Seal the box only when containing exactly the required items

## Retrieved Lessons
- From conditional-item-inclusion-policy: 
  - Member status drives inclusion of 'a' and 'b'
  - Birthday status requires 'c'
  - 'f' is always required
  - 'e' and 'y' are excluded when their conditions are not met
- From multi-select-gb07-r18: 
  - First_order=true would require 'a' and 'b' (though not applicable here)
  - Courier=true would require 'f' (already enforced)
- From multi-select-gb07-r06: 
  - 'e' is conditionally required with gift_wrap=true (not applicable)
  - 'y' is excluded when gift_wrap=false (confirmed)

## Execution Checklist
1. Verify order attributes: birthday=true, member=true, gift_wrap=false
2. Confirm shelf items: a (Tea), b (Cookies), c (Birthday card), f (Extra cushioning pad) are available
3. Execute pack operations in any order:
   - pack("a")
   - pack("b")
   - pack("c")
   - pack("f")
4. Confirm box contains exactly: ["a", "b", "c", "f"]
5. Call seal() when box status is open and contains exactly the required items

## Cautions
- Do not include 'e' or 'y' without explicit gift_wrap=true
- Always include 'f' regardless of attributes
- Verify the box contains exactly four items before sealing
- Avoid adding extra units or items not specified in the rules
- If any attribute changes, re-evaluate required items

Current observations and environment feedback always override this skill.