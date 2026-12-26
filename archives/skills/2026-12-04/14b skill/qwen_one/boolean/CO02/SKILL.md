

### Skill: Determine Team Ownership Based on File Path

**Rule:**
- **Condition 1:** If the path starts with `sdk/tests/` **and** ends with `.py`, label `@example/quality`.
- **Condition 2:** If the path starts with `sdk/src/payments/` **and** ends with `.ts`, label `@example/payments`.
- **Condition 3:** If the path contains `generated` or `models` **and** ends with `.py`, label `@example/core`.
- **Default:** Label `@example/sdk-tooling`.

**Supporting Trajectories:**
- **H02:** `sdk/src/payments/v2/custom/codecs/refund_codec.ts` → `.ts` and `payments` → `@example/payments` ✅
- **H06:** `sdk/tests/orders/v2/custom/models/test_dispatch.py` → `tests` and `.py` → `@example/quality` ✅
- **H17:** `sdk/src/payments/v2/custom/models/refund.py` → `models` and `.py` → `@example/core` ✅
- **H18:** `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` → `tests` and `.py` → `@example/quality` ✅

**Unresolved Alternatives:**
- Paths with `generated` or `models` and `.ts` (e.g., H01) may require further rules to distinguish between `@example/core` and `@example/payments`. Current data does not clarify this edge case.