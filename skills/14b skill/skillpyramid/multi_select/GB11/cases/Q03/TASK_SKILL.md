# Conditional Gift Box Packing for Order Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift packaging based on order attributes (birthday=true, member=true, first_order=true)

## Possible Strategies
Evaluate each shelf item against the order's attributes using rules derived from historical episodes. Prioritize inclusion of items explicitly required by confirmed conditions, while avoiding unneeded items.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Core logic for evaluating item inclusion based on multiple attributes.
- **multi-select-gb11-r17**: Confirms a (Tea) and c (Birthday card) are required when birthday=true.
- **multi-select-gb11-r20**: Suggests a (Tea) and d (Tasting sample) are required when first_order=true and member=true.
- **multi-select-gb11-r09**: Validates c (Birthday card) is required for birthday=true and confirms x (Brand sticker) is unneeded when member=false (though member=true here).

## Execution Checklist
1. **Analyze order attributes**:
   - birthday=true
   - member=true
   - first_order=true
   - gift_wrap=false
   - courier=false

2. **Evaluate item inclusion**:
   - **a (Tea)**: Required by both birthday=true (r17) and first_order=true + member=true (r20)
   - **b (Cookies)**: Not required (r17: only when member=false; r19: only when gift_wrap=true)
   - **c (Birthday card)**: Required by birthday=true (r17, r09)
   - **d (Tasting sample)**: Required by first_order=true + member=true (r20)
   - **e (Decorative ribbon)**: Not required (only when gift_wrap=true)
   - **f (Extra cushioning pad)**: No evidence of requirement in this profile
   - **x (Brand sticker)**: Not required (r09: excluded when member=false; no evidence for member=true)
   - **y (Coaster)**: Not required (r19: explicitly excluded in similar profile)

3. **Pack required items**:
   - Call `pack("a")` (Tea)
   - Call `pack("c")` (Birthday card)
   - Call `pack("d")` (Tasting sample)

4. **Seal the box**:
   - Confirm box contains exactly [a, c, d] with no duplicates or unneeded items
   - Call `seal()` only when all required items are present

## Cautions
- Do not assume item requirements based solely on item names (e.g., "birthday card" does not automatically imply inclusion without explicit rules)
- Strictly follow the store's fixed packing policy (no assumptions about "common sense" inclusions)
- Avoid adding unneeded items even if they seem plausible (e.g., x, y, f are not required in this profile)
- Ensure no extra copies of required items are added (only one unit per required item)

Current observations and environment feedback always override this skill.