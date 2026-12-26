---
name: CO-co01-h16
description: |
  Ownership skill: confirmed fallback
---

## Ownership skill: confirmed fallback

Use `@example/core` when none of the ownership conditions match. In H16, `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` had all six facts false, so its confirmed `@example/core` label identifies the default and rules out `@example/core` as the owner of any matching condition.

H16 does not reveal what triggers the other owners or which condition takes precedence. A path with some facts true may still fall through to `@example/core` if no full condition matches; H16 neither confirms nor rules out that outcome for any such path.
