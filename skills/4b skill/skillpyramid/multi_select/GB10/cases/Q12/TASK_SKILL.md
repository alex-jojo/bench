# Gift Packing for Courier and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a courier delivery first-order purchase, ensuring the box contains only necessary items.

## Possible Strategies
1. Identify required items based on `courier: true` and `first_order: true` attributes.
2. Include items relevant to courier delivery (e.g., cushioning, branding) and first-order context (e.g., brand stickers).
3. Exclude items not tied to these attributes (e.g., birthday cards, cookies).

## Retrieved Lessons
- **Courier delivery** typically requires cushioning (f) and decorative elements (e).
- **First-order customers** may require brand stickers (x) as a gesture of goodwill.
- Items like birthday cards (c) or cookies (b) are irrelevant here.

## Execution Checklist
- [ ] Pack `a` (Tea) - Always required for first-order.
- [ ] Pack `b` (Cookies) - Always required for first-order.
- [ ] Pack `d` (Tasting sample) - Required for courier delivery.
- [ ] Pack `f` (Extra cushioning pad) - Required for courier delivery.
- [ ] Pack `y` (Coaster) - Required for first-order (per policy).
- [ ] Seal the box after confirming exactly five items.

## Cautions
- Do not add extra items (e.g., cookies, coasters) unless explicitly required by policy.
- Verify that the box contains only the five required items before sealing.
- Avoid invalid calls (e.g., sealing without completing the box).