

# Merged Decision Procedure for Path Ownership

## Priority Conditions

1. **Condition a**:  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), **assign `@example/payments`**.  
   - **Override**: No other condition takes precedence over this rule.  
   - **Example**: `sdk/tests/payments/v2/generated/file.py` → `@example/payments`.

2. **Condition b**:  
   If the path starts with `sdk/tests/` **and** condition a is false:  
   - **Check for `generated` (c), `v2` (d), or `models` (e)** at any depth.  
     - If **any** of these are present → **`@example/sdk-tooling`**.  
     - If none are present → **`@example/core`**.  
   - **Example**: `sdk/tests/orders/v2/generated/file.py` → `@example/sdk-tooling`.  
   - **Example**: `sdk/tests/core/file.txt` → `@example/core`.

3. **Non-Tests Paths (Condition b is false)**:  
   If the path does **not** start with `sdk/tests/` and condition a is false:  
   - **Check for combinations of conditions c, d, e, and f**:  
     - If **`v2` (d)** and **`.py` (f)** are both present → **`@example/payments`** (H05).  
     - If **`v2` (d)** or **`models` (e)** are present → **`@example/quality`** (H14).  
     - If **`generated` (c)** and **`models` (e)** are present → **`@example/core`** (H15).  
     - If **`models` (e)** and **`.py` (f)** are present → **`@example/core`** (H20).  
   - **Default**: If none of the above apply → **`@example/core`**.  

---

## Unresolved Conflicts

1. **Conflict between H05 and H14**:  
   - **H05** suggests `v2` + `.py` → `@example/payments`.  
   - **H14** suggests `v2` or `models` → `@example/quality`.  
   - **Resolution**: Prioritize **H14** (explicit mention of `v2`/`models` overriding `payments`), but note this contradicts H05. Further data is needed.  

2. **Conflict in Non-Tests Logic**:  
   - **H05** and **H14** provide conflicting mappings for `v2`-related paths.  
   - **H12** implies `v2` alone → `@example/payments`, but this is unconfirmed.  

---

## Instance-Specific Guidance

- **Always prioritize condition a** (payments in `sdk/src/` or `sdk/tests/`).  
- **For `sdk/tests/` paths**, check for `generated`, `v2`, or `models` to assign to `@example/sdk-tooling`.  
- **For non-tests paths**, evaluate combinations of `v2`, `models`, and `.py` carefully, noting unresolved conflicts.  
- **Default to `@example/core`** only if no conditions apply.  

---

## Example Scenarios

| Path | Label | Reason |
|------|-------|--------|
| `sdk/src/payments/v2/models/file.py` | `@example/payments` | Condition a is true. |
| `sdk/tests/orders/v2/generated/file.py` | `@example/sdk-tooling` | Condition b is true, and `generated`/`v2` are present. |
| `sdk/src/orders/v2/models/file.py` | `@example/quality` | Condition a is false; `v2` and `models` are present (H14). |
| `sdk/src/orders/v2/file.py` | `@example/payments` | Conflict: H05 suggests payments, H14 suggests quality. Use H14 unless clarified. |