

### Skill: Path-Based Team Assignment for SDK Files

**Guidance:**
- **@example/core**: Assign when the path starts with `sdk/tests/payments/` or `sdk/src/payments/` and contains the directory `generated` or `models` (e.g., `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`).
- **@example/payments**: Assign when the path starts with `sdk/src/orders/` or `sdk/tests/orders/` and contains the directory `generated` or `models` (e.g., `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts`).
- **@example/quality**: Assign when the path starts with `sdk/src/orders/` or `sdk/tests/orders/` and contains the directory `custom` alongside `codecs` (e.g., `sdk/src/orders/v2/custom/codecs/dispatch_codec.py`).
- **Default**: Use `@example/quality` if none of the above conditions are met.

**Unresolved Alternatives:**
- Cases involving `custom` and `models` under `payments` (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`) are ambiguously labeled as `@example/core` in some submissions but may require further clarification.
- Files in `sdk/src/payments/` or `sdk/tests/payments/` without `generated`/`models` (e.g., `sdk/src/payments/v1/custom/models/refund.py`) may default to `@example/quality` if not explicitly covered by other rules.