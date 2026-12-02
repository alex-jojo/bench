

To determine the correct team ownership for a given file path, we evaluate the following conditions in order:

1. **Check if the path is under `sdk/tests/` (condition b)**:  
   - If true, the team is `@example/quality`.  
   - This is the first priority, as test files are typically handled by the quality team.

2. **Check if the path contains any of the following directory components** (conditions c, d, e, or f):  
   - `generated` (c), `v2` (d), `models` (e), or a filename ending with `.py` (f).  
   - If any of these are present, the team is `@example/core`.  
   - This is the second priority, as files involving generated code, versioning, or Python files are often part of core infrastructure.

3. **Check if the path is under `sdk/src/payments/` (condition a)**:  
   - If true, the team is `@example/payments`.  
   - This is the third priority, as files in the `payments` directory are typically part of the payments module.

4. **Default**: If none of the above conditions apply, the team is `@example/sdk-tooling`.  
   - This is the fallback for files not explicitly categorized by the above rules.

---

### Key Observations:
- **`@example/quality`** is assigned to files under `sdk/tests/` (e.g., H03, H15, H17).
- **`@example/core`** is assigned to files with `generated`, `v2`, `models`, or `.py` (e.g., H01, H04, H05, H06, H09, H10, H11, H19).
- **`@example/payments`** is assigned to files under `sdk/src/payments/` (e.g., H08, H16), but **not always** (e.g., H09, H14, H16).
- **`@example/sdk-tooling`** is assigned to files that do not fit any of the above (e.g., H18, H20).

---

### Skill Induction:
**Rule**:  
If a file path starts with `sdk/tests/`, it belongs to `@example/quality`.  
If it contains `generated`, `v2`, `models`, or ends with `.py`, it belongs to `@example/core`.  
If it is under `sdk/src/payments/`, it belongs to `@example/payments`.  
Otherwise, it belongs to `@example/sdk-tooling`.

**Example**:
- `sdk/src/payments/v2/generated/codecs/refund_codec.py` → `@example/core` (due to `generated`).
- `sdk/src/payments/v1/generated/models/refund.py` → `@example/payments` (due to `payments` directory).
- `sdk/tests/payments/v2/custom/models/test_refund.py` → `@example/core` (due to `models` and `.py`).

**Unresolved Alternative**:  
If a file is under `sdk/src/payments/` but also contains `generated` or `v2`, the team is ambiguous and requires further context.