

The skill involves determining the team based on directory and filename patterns. Here's the derived rule:

1. **Check for `payments` in the directory**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**.  
   *Example*: `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → payments.

2. **Check for `generated` in the directory**:  
   - If the path contains `generated` and `models`, the team is **@example/quality**.  
   - If the path contains `generated` but not `models`, the team is **@example/sdk-tooling**.  
   *Examples*:  
   - `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → quality.  
   - `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → sdk-tooling.

3. **Check for `models` in the directory**: If the path contains `models` but not `generated`, the team is **@example/quality**.  
   *Example*: `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → quality (already covered in step 2).

4. **Default**: If none of the above apply, the team is **@example/core**.  
   *Example*: `sdk/src/orders/v1/custom/models/dispatch.py` → core.

**Unresolved Alternatives**:  
- H02 (`sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts`) was labeled `@example/core` despite being in the `payments` directory. This may indicate an exception (e.g., version `v1` maps to core) or a missing rule for `.test.ts` files. Further data is needed to clarify.