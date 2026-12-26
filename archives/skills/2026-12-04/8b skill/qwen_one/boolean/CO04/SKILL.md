

Based on the historical submissions and feedback, the team ownership can be determined by the following rules:

1. **Payments Team**: Files in `sdk/src/payments/` or `sdk/tests/payments/` are owned by `@example/payments`.  
2. **SDK-Tooling Team**: Files in `sdk/tests/` or `sdk/src/` that contain directories like `generated`, `v2`, or `models` are owned by `@example/sdk-tooling`.  
3. **Quality Team**: Files in `sdk/tests/` that do not match the above criteria (e.g., `custom` directories without `generated`, `v2`, or `models`) are owned by `@example/quality`.  
4. **Core Team**: Files in `sdk/src/` that are not in `payments` and do not match the `generated`, `v2`, or `models` criteria are owned by `@example/core`.  

### Skill for Future Cases
**Rule**:  
- **Payments**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
- **SDK-Tooling**: If the path contains `generated`, `v2`, or `models` in any directory (regardless of `src` or `tests`).  
- **Quality**: If the path is in `sdk/tests/` but does not match Payments or SDK-Tooling criteria.  
- **Core**: If the path is in `sdk/src/` and does not match Payments or SDK-Tooling criteria.  

**Unresolved Alternatives**:  
- Ambiguity in `generated`/`models` directories in `sdk/tests/` sometimes maps to `quality` (e.g., H03) or `sdk-tooling` (e.g., H06).  
- Files with `custom` directories in `sdk/tests/` may belong to `quality` or `payments` depending on context.  

**Example**:  
- `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → `@example/payments` (matches Payments rule).  
- `sdk/tests/orders/v1/generated/models/dispatch.test.ts` → `@example/sdk-tooling` (contains `generated`).  
- `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality` (conflict in H03 suggests edge cases).  

This skill prioritizes the presence of `payments` in the path for Payments, and `generated`, `v2`, or `models` for SDK-Tooling, with fallbacks for Quality and Core.