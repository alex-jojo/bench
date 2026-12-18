# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack items based on order attributes using reusable conditional rules.

## Possible Strategies
1. Evaluate order attributes (birthday, gift_wrap, etc.) to determine required items
2. Identify required shelf items based on policy
3. Pack exactly one unit of each required item
4. Seal the box with no extra items

## Retrieved Lessons
- When `gift_wrap` is false, include 'd' (Tasting sample)
- Exclude items with no defined attribute linkage
- Follow fixed policy over intuitive expectations

## Execution Checklist
1. Check order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false
2. Confirm 'd' (Tasting sample) is required when `gift_wrap` is false
3. Pack 'd' using `pack('d')`
4. Verify box contains exactly one unit of 'd'
5. Call `seal()` to complete the process

## Cautions
- Assume no active flags unless explicitly stated
- Verify item requirements against all applicable attributes
- If additional attributes become active, re-evaluate requirements
- Do not include items with no defined attribute linkage

Current observations and environment feedback always override this skill.