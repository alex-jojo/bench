

**Decision Policy:**

1. **If** the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (**a**) **AND** contains `generated`, `models`, or `v2` (**c**, **d**, or **e**), assign **@example/sdk-tooling**.  
2. **If** the path starts with `sdk/tests/` (**b**) **AND** the filename ends with `.py` (**f**), assign **@example/core**.  
3. **If** the path starts with `sdk/tests/` (**b**) **AND** contains `generated`, `models`, or `v2` (**c**, **d**, or **e**), assign **@example/quality**.  
4. **Default** to **@example/payments** if none of the above apply.  

**Rationale:**  
- **Condition 1** prioritizes paths under `payments` with `generated`, `models`, or `v2` (e.g., `sdk/tests/payments/v2/generated/models/...`) as **@example/sdk-tooling**, aligning with CO05-001, CO05-002, and CO05-008.  
- **Condition 2** assigns `.py` files under `sdk/tests/` (e.g., `sdk/tests/orders/v1/custom/models/test_dispatch.py`) to **@example/core**, matching CO05-005.  
- **Condition 3** handles `sdk/tests/` paths with `generated`, `models`, or `v2` but without `.py` (e.g., `sdk/tests/orders/v2/generated/models/dispatch.test.ts`) as **@example/quality**, consistent with CO05-007.  
- **Default** retains **@example/payments** for paths under `payments` without `generated`, `models`, or `v2` (e.g., `sdk/src/payments/order.py`), as in CO05-003.  

**Uncertainty:**  
- The rule may misclassify paths like `sdk/tests/orders/v2/generated/...` (e.g., CO05-001’s `sdk/tests/orders/v2/generated/models/dispatch.test.ts`) if the correct label is **@example/quality** instead of **@example/core**. This ambiguity reflects conflicting evidence in the training data.