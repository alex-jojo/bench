

**Decision Policy:**  
1. **If** the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (**a**) → assign **@example/payments**.  
2. **Else if** the path starts with `sdk/tests/` (**b**) → assign **@example/quality**.  
3. **Else if** any directory component is `generated`, `v2`, or `models` (**c, d, e**) → assign **@example/sdk-tooling**.  
4. **Default** → assign **@example/core**.  

**Explanation:**  
- **Condition 1 (a)**: Prioritizes paths directly under `payments` (e.g., `sdk/src/payments/...`, `sdk/tests/payments/...`) as **@example/payments**, overriding other rules (e.g., `generated`, `v2`, or `models` directories).  
- **Condition 2 (b)**: Assigns **@example/quality** to test paths not under `payments` (e.g., `sdk/tests/orders/...`).  
- **Condition 3 (c, d, e)**: Assigns **@example/sdk-tooling** to paths with `generated`, `v2`, or `models` directories (e.g., `sdk/src/models/file.py`, `sdk/tests/other/v2/generated/...`).  
- **Default (core)**: Captures all remaining cases (e.g., non-test, non-sdk-tooling, non-payments paths like `sdk/src/orders/...`).  

**Uncertainty:**  
- The public fact **f** (filename ends with `.py`) is not explicitly used in this policy. While some submissions reference `.py` files (e.g., `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`), no clear rule links **f** to a specific label. If **f** must be incorporated, it would require redefining conditions (e.g., adding a rule for `.py` files in `sdk/tests/` → **@example/core**), but this would conflict with existing logic. The current policy adheres to the historical data and fact usage constraints.