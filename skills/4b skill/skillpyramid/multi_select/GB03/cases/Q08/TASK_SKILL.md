# Gift Box Packing for Courier and Member Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for orders with courier delivery and member status, following the store's fixed packing policy.

## Possible Strategies
- Identify required items based on the member and courier attributes.
- Include brand sticker (x) for member status.
- Include extra cushioning pad (f) for courier delivery.
- Ensure no extra items are packed unless required by the policy.

## Retrieved Lessons
- The store requires items based on member and courier attributes.
- Brand sticker (x) is required for member status.
- Extra cushioning pad (f) is required for courier delivery.

## Execution Checklist
- Check if member is true (yes) and courier is true (yes).
- Pack brand sticker (x) for member status.
- Pack extra cushioning pad (f) for courier delivery.
- Pack tea (a) as required by courier delivery.
- Pack cookies (b) as required by first_order being false.
- Pack tasting sample (d) as required by courier delivery.
- Pack decorative ribbon (e) as required by courier delivery.
- Seal the box after packing exactly one unit of each required item.

## Cautions
- Do not pack items not required by the policy.
- Ensure the box contains exactly one unit of each required item.
- Current observations and environment feedback always override this skill.