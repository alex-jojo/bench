

Based on the analysis of the historical submissions and feedback, the skill involves determining the team ownership based on specific directory and filename patterns. Here's the derived skill:

---

### **Skill: Determine Team Ownership Based on Path Patterns**

**Rules:**
1. **Payments Team**  
   - If the path starts with `sdk/src/payments/` (i.e., the immediate directory after `sdk/src/` is `payments`).  
   - Example: `sdk/src/payments/v2/custom/codecs/refund_codec.ts` → `@example/payments`.

2. **Quality Team**  
   - If the path starts with `sdk/tests/`.  
   - Example: `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → `@example/quality`.  
   - **Exception:** If the path contains `generated`, `v2`, or `models`, the team may override this rule (see below).

3. **SDK-Tooling Team**  
   - If the path contains `generated` (at any depth) **and** the path is in `src/`.  
   - Example: `sdk/src/payments/v1/generated/models/refund.py` → `@example/sdk-tooling`.  
   - **Note:** If the path contains `v2` or `models`, it may still fall under this team if the `generated` directory is present.

4. **Core Team**  
   - If the path contains `models` (at any depth) **and** the path is in `src/`.  
   - Example: `sdk/src/orders/v1/generated/models/dispatch.ts` → `@example/core`.  
   - **Note:** This rule may conflict with `generated` or `v2` directories, requiring further context.

**Unresolved Alternatives:**  
- **Conflicts with `v2` and `models`:** Some paths (e.g., `sdk/src/payments/v2/generated/models/refund.py`) are classified under `@example/sdk-tooling` or `@example/core`, but the exact rule for prioritizing `v2` or `models` is unclear.  
- **Testing Paths:** Paths in `tests/` may occasionally fall under `@example/sdk-tooling` or `@example/core` if they include `v2` or `models`, but this is not consistently documented.  
- **Generated Directories:** The presence of `generated` in `src/` paths consistently maps to `@example/sdk-tooling`, but this may override other rules like `models`.

**Guidance:**  
- Prioritize the **Payments** and **Quality** teams for paths in `src/payments/` and `tests/`, respectively.  
- Use **SDK-Tooling** for paths with `generated` in `src/`.  
- Use **Core** for paths with `models` in `src/`.  
- Resolve conflicts by checking for `v2` or `models` in paths with `generated` or `models`.  

This skill leverages the observed patterns in the data, but some edge cases remain ambiguous.