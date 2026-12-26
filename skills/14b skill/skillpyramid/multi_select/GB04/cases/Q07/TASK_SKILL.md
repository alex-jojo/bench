# Gift Box Packing Policy Implementation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes (birthday, member, first_order, gift_wrap, courier) and pack them exactly once before sealing.

## Possible Strategies
1. Evaluate each shelf item against order attributes using predefined rules from historical records
2. Prioritize items confirmed by reward points in successful attempts
3. Exclude items that caused failures in historical attempts unless new evidence suggests otherwise

## Retrieved Lessons
- **multi-select-gb04-r10**: Confirmed that gift_wrap=true requires decorative ribbon (e), and first_order=true requires tea (a) and cookies (b)
- **multi-select-gb04-r02**: Confirmed that member=true and first_order=false requires tea (a) and cookies (b)
- **multi-select-gb04-r14**: Confirmed that birthday=true requires birthday card (c) and gift_wrap=true requires decorative ribbon (e)

## Execution Checklist
1. Check order attributes: birthday=true, gift_wrap=true, member=true, first_order=false, courier=false
2. Apply packing rules:
   - Pack tea (a) because member=true and first_order=false (from r02)
   - Pack cookies (b) because member=true and first_order=false (from r02)
   - Pack birthday card (c) because birthday=true (from r14)
   - Pack decorative ribbon (e) because gift_wrap=true (from r14)
3. Verify no other items are required:
   - Exclude tasting sample (d) as it caused failure in r10
   - Exclude extra cushioning pad (f), brand sticker (x), and coaster (y) as no evidence of requirement
4. Pack each required item exactly once (a, b, c, e)
5. Seal the box when all required items are included and no extras

## Cautions
- Do not assume item inclusion based on attribute names alone (e.g., "birthday" does not automatically require the birthday card)
- Policy may require items that seem unrelated to attributes
- Must strictly follow packing rules even if they contradict expectations
- Verify each item against multiple historical records to resolve conflicts

Current observations and environment feedback always override this skill.