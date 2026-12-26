

### Skill: File Ownership Based on Path Components

**Rule:**  
If the file path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. Otherwise, if the path contains `generated` and `codecs`, assign to `@example/sdk-tooling`. If the path contains `generated` and `models`, assign to `@example/quality`. If the path contains `custom` and `codecs` or `custom` and `models`, assign to `@example/core`. Otherwise, assign to `@example/core`.

---

### Key Observations:
- **Payments Team (`@example/payments`)**:  
  Files under `sdk/src/payments/` or `sdk/tests/payments/` are assigned to this team **unless** they contain `generated` or `models` (which still fall under payments, as seen in H13 and H20).  
  *Example*: `sdk/src/payments/v2/generated/models/refund.py` → `@example/payments`.

- **SDK Tooling (`@example/sdk-tooling`)**:  
  Files with `generated` and `codecs` in the path.  
  *Example*: `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` → `@example/sdk-tooling`.

- **Quality (`@example/quality`)**:  
  Files with `generated` and `models` in the path.  
  *Example*: `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality`.

- **Core (`@example/core`)**:  
  Files with `custom` and `codecs` or `custom` and `models` in the path.  
  *Example*: `sdk/src/orders/v2/custom/models/dispatch.py` → `@example/core`.

---

### Unresolved Alternatives:
- **Version (`v1` vs `v2`)**: No clear impact on ownership. Both versions under `payments` (e.g., H01 and H02) are handled differently based on other path components.
- **Filename extension (`.py` vs `.test.ts`)**: No observed effect on team assignment.

---

### Guidance for Future Cases:
- **Start with the directory after `sdk/src/` or `sdk/tests/`**. If it's `payments`, assign to `@example/payments`.
- **Check for `generated` or `custom`** in the path. Use this to determine whether the file belongs to `@example/quality`, `@example/sdk-tooling`, or `@example/core`.
- **Default to `@example/core`** if none of the above conditions apply.