---
name: gb02-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Rules
- pack('c') when birthday is true
- pack('e') when gift_wrap is true
- pack('f') when courier is true or gift_wrap is true
- pack('a') when first_order is true or member is true
- pack('b') when first_order is true or member is true
- pack('x') when member is true

## Exclusions
- do not pack 'd' (Tasting sample), 'y' (Coaster), or 'x' when member is false

## Notes
- 'a' and 'b' may also be required when courier is true (unconfirmed)
- 'e' is required when gift_wrap is true (confirmed)
- 'f' is required when courier is true or gift_wrap is true (confirmed)

## Key Observations
- R02: 'a', 'b', 'e', 'f' required when gift_wrap is true
- R04: 'a', 'b', 'd', 'e' required when first_order is true
- R14: 'a', 'b' required when first_order is true
- R16: 'a', 'b' required when first_order is true
- R15: 'a', 'b' packed when courier is true (unconfirmed)
- R06: 'x' required when member is true
- R10: 'c' required when birthday is true
- R13: 'c' packed when birthday is false (invalid)
- R19: 'e' required when gift_wrap is true
