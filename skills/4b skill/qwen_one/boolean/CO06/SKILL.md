

To determine the correct team for a file path, we follow a structured approach based on the given rules and feedback from historical submissions. The key insight is that the **presence of "payments" in the directory structure** (via `sdk/src/payments/` or `sdk/tests/payments/`) or the **presence of "v2" in the path** often indicates the `@example/payments` team, especially when combined with other contextual clues like file extensions or directory names.

### Skill: Team Assignment Based on Path Structure
**Rule 1: If the path contains "payments" in the directory (e.g., `sdk/src/payments/` or `sdk/tests/payments/`), assign to `@example/payments`.**  
**Rule 2: If the path contains "v2" in any directory, assign to `@example/payments`.**  
**Rule 3: If the path starts with `sdk/tests/`, assign to `@example/core`.**  
**Rule 4: If the path contains "generated", "models", or "v2" in any directory, assign to `@example/quality`.**  
**Rule 5: Default to `@example/sdk-tooling` if none of the above conditions apply.**

### Example Application:
- **`sdk/src/payments/v2/custom/models/refund.py`** → Contains "payments" → `@example/payments`.  
- **`sdk/src/orders/v2/custom/codecs/dispatch_codec.py`** → Contains "v2" → `@example/payments`.  
- **`sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`** → Starts with `sdk/tests/` → `@example/core`.  
- **`sdk/src/payments/v1/custom/models/refund.ts`** → Contains "payments" → `@example/payments`.  

This approach resolves ambiguities by prioritizing directory names and versioning (e.g., "v2") as strong indicators of the `payments` team, while other conditions (like test files or generated code) align with `quality` or `core`. The default is reserved for cases where no clear rule applies.