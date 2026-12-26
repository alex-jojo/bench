

## Combined Decision Procedure for Path-to-Team Mapping

### **Evaluation Order & Rules**  
1. **Condition a**:  
   - If the directory **immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`**, assign to `@example/payments`.  
   - **Example**: `sdk/src/payments/...`, `sdk/tests/payments/v2/...` → `@example/payments`.  
   - **Overrides**: Other conditions (e.g., `generated`, `v2`, `models`, `.py`) are ignored if **a** is true.  

2. **Condition b**:  
   - If the path **starts with `sdk/tests/`**, assign to `@example/quality`.  
   - **Example**: `sdk/tests/orders/...`, `sdk/tests/payments/...` → `@example/quality`.  
   - **Exception**: If the path also contains `generated`, `v2`, or `models` (conditions c/d/e) **and** ends with `.py` (condition f), **conflict exists** between `@example/quality` and `@example/sdk-tooling` (see unresolved alternatives).  

3. **Condition c/d/e + f**:  
   - If **any directory component is `generated`**, `v2`, or `models` **and** the file ends with `.py`, assign to `@example/sdk-tooling`.  
   - **Example**: `sdk/src/.../v2/models/file.py`, `sdk/tests/.../generated/file.py` → `@example/sdk-tooling`.  

4. **Default**:  
   - If none of the above apply, assign to `@example/core`.  

---

### **Unresolved Alternatives**  
- **Conflict in `sdk/tests/` paths**:  
  - **H03, H07, H11**: Paths starting with `sdk/tests/` → `@example/quality`.  
  - **H14, H17**: Paths starting with `sdk/tests/` **and** containing `generated`, `v2`, or `models` → `@example/sdk-tooling`.  
  - **Resolution needed**: Does the presence of `generated`, `v2`, or `models` in `sdk/tests/` paths override the default `@example/quality`?  

- **Priority of `generated`, `v2`, or `models`**:  
  - **H02, H06, H10, H15**: These directories with `.py` files → `@example/sdk-tooling`.  
  - **H19**: `v2` and `models` alone (without `generated`) may not trigger `@example/sdk-tooling` unless combined with `.py`.  

- **Ambiguity in `@example/core`**:  
  - **H09, H19**: Files in `sdk/src/` or `sdk/tests/` without `payments`, `generated`, `v2`, `models`, or `.py` → `@example/core`.  

---

### **Instance-Specific Guidance**  
- **Prioritize `payments` directories** (`a`) for `@example/payments`, even if deeper components like `v2` or `models` exist.  
- **For `sdk/tests/` paths**:  
  - Assign to `@example/quality` unless `generated`, `v2`, or `models` (with `.py`) are present.  
  - **Note**: This may require re-evaluation if conflicting evidence emerges.  
- **Use `@example/sdk-tooling`** for files with `generated`, `v2`, or `models` **and** `.py` extensions, unless `a` or `b` applies.  
- **Default to `@example/core`** only when no other conditions match.  

---

### **Example Applications**  
| Path | Decision | Reason |  
|------|----------|--------|  
| `sdk/src/payments/v2/models/refund.py` | `@example/payments` | Condition **a** applies. |  
| `sdk/tests/orders/v2/generated/file.py` | `@example/quality` or `@example/sdk-tooling` | Conflict: **b** vs **c/d/e + f**. |  
| `sdk/src/orders/v1/custom/models/dispatch.py` | `@example/core` | No `payments`, `generated`, `v2`, or `models` with `.py`. |  
| `sdk/tests/payments/v2/generated/test.py` | `@example/payments` | Condition **a** takes precedence over **b**. |