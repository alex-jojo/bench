

Based on the historical submissions and feedback, the skill to determine the owning team for a file path in the repository is as follows:

---

### **Skill: Path-based Team Ownership Rule**
1. **Priority Condition (Generated Files):**  
   If the path contains the directory `generated` at any depth, the team is **@example/core**.  
   - *Examples:* `sdk/src/payments/v1/generated/codecs/refund_codec.ts` (H06), `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` (H09).  
   - *Rationale:* Files in `generated` directories are typically infrastructure or code generation tools, owned by the core team.

2. **Second Priority Condition (v2 Directories):**  
   If the path contains the directory `v2` at any depth, the team is **@example/sdk-tooling**.  
   - *Examples:* `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` (H02), `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` (H09).  
   - *Rationale:* `v2` often indicates versioning or tooling-related code, which falls under SDK tooling.

3. **Third Priority Condition (Test Directories):**  
   If the path starts with `sdk/tests/`, the team is **@example/quality**.  
   - *Examples:* `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` (H05), `sdk/tests/payments/v2/custom/models/refund.test.ts` (H03).  
   - *Rationale:* Test files are typically owned by the quality assurance team, unless explicitly categorized otherwise.

4. **Default Condition (Payments Directories):**  
   If the path is in `sdk/src/payments/` or `sdk/tests/payments/` (but not under `generated`, `v2`, or `tests`), the team is **@example/payments**.  
   - *Examples:* `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` (H03), `sdk/tests/payments/v1/custom/models/refund.test.ts` (H08).  
   - *Rationale:* Files directly under `payments` (excluding versioning or generated code) are business logic for payments, owned by the payments team.

---

### **Unresolved Alternatives**
- **Model Files:** Some paths include `models` (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`), but no explicit rule for `models` was derived. This could imply a separate rule or overlap with existing conditions.
- **Python Files:** The `.py` extension (condition f) was not explicitly used in any rule, suggesting it may not be a standalone factor.

This skill prioritizes generated, versioned, and test directories while defaulting to payments for core payment-related paths.