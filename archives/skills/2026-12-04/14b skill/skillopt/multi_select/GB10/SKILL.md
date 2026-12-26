

## Packing Policy Rules

Evaluate each shelf item against the order attributes using these rules:

- **Birthday card (c)**: Required if `birthday` is true
- **Extra cushioning pad (f)**: Required if `courier` is true
- **Gift wrap items (e, y)**: Required if `gift_wrap` is true
- **Member-exclusive items (x)**: Required if `member` is true
- **First-order items (d)**: Required if `first_order` is true

Only pack items that match at least one of the order's attributes per the store's fixed policy.

## Item Inclusion Rules
Never pack items that are not required by the policy. If uncertain about an item's requirement status, skip it rather than including it. Extra items disqualify the box even if required items are present.

## Required Item Verification
Before sealing, cross-check the box contents against your determined required item list. Ensure exactly one unit of every required item is present and no additional items are included.

## Sealing Protocol
Only call seal() when: (1) All required items are present in the box, (2) No extra items are included, and (3) The box status is open. Verify these conditions explicitly before sealing.
