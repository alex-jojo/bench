# Gift Box Attribute Packer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (member, gift_wrap, etc.) and seal it according to strict validation rules.

## Possible Strategies
Use attribute-based rules to determine required items, pack each once, then seal. Verify against known inclusion logic from atomic skill.

## Retrieved Lessons
- **attribute-based-item-inclusion-checks-and-sealing**: Core logic for item inclusion based on attributes like gift_wrap (includes 'e' when true).
- **multi-select-gb12-r09**: Handles member/gift_wrap profiles by including 'e' (Decorative ribbon) for gift_wrap=true.
- **multi-select-gb12-r05**: Validates exact unit counts and ensures no unneeded items are packed.

## Execution Checklist
1. Evaluate order attributes:
   - Include 'e' (Decorative ribbon) if `gift_wrap` is true.
   - No other items are required for current attributes (`member=true`, `gift_wrap=true`, `courier=false`, `first_order=false`, `birthday=false`).
2. Pack one unit of 'e' using `pack("e")`.
3. Ensure no unneeded items (e.g., 'a', 'b', 'c', 'd', 'f', 'x', 'y') are included.
4. Seal the box using `seal()` only when exactly one unit of required items is present.

## Cautions
- Do not assume item requirements based on names; strictly follow policy.
- Verify attribute dependencies for each item (e.g., 'e' only if gift_wrap=true).
- Sealing must occur only after all required items are included and no extras exist.

Current observations and environment feedback always override this skill.