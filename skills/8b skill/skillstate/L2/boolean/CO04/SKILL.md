

The decision policy is structured to prioritize conditions based on directory structure and filename, ensuring each fact (a, b, c, d, e, f) is used exactly once across three conditions and the default.  

---

**Conditions in order:**  
1. **Condition a**: If the path is in a directory named `payments` immediately after `sdk/src/` or `sdk/tests/`, assign `@example/payments`.  
2. **Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`.  
3. **Condition (c OR d OR e OR f)**: If the path contains any directory named `generated`, `v2`, or `models` (at any depth) **or** the filename ends with `.py`, assign `@example/sdk-tooling`.  

**Default**: If none of the above apply, assign `@example/core`.  

---

**Label assignments:**  
- `@example/payments` → Condition a  
- `@example/quality` → Condition b  
- `@example/sdk-tooling` → Condition (c/d/e/f)  
- `@example/core` → Default  

---

**Rationale:**  
- **Condition a** (payments directory) explicitly overrides other conditions (e.g., `v2`, `generated`, or `.py` files) as seen in correct submissions (e.g., `sdk/tests/payments/v2/generated/models/refund_codec.test.ts`).  
- **Condition b** (sdk/tests/) takes precedence over `generated/v2/models` directories in paths like `sdk/tests/orders/v2/generated/models/dispatch.test.ts`, ensuring quality team ownership.  
- **Condition (c/d/e/f)** captures tooling-specific contexts (e.g., `generated`, `v2`, `models`, or `.py` files) to route to `@example/sdk-tooling`.  
- The **default** handles all other cases, such as `sdk/src/orders/...` without `payments` or tooling markers.  

Each fact (a, b, c, d, e, f) is used exactly once, and labels are assigned uniquely.