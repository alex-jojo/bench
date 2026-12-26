

To determine the team that owns a file in this repository, we analyze the path based on a structured set of rules that prioritize certain patterns. The skill derived from the historical submissions is as follows:

---

### **Skill: Team Ownership Based on Path Patterns**

1. **If the path is in `sdk/tests/payments/...` and contains the directory `custom`:**
   - **Team:** `@example/payments`

2. **If the path is in `sdk/tests/payments/...` and contains the directory `generated`:**
   - **Team:** `@example/core`

3. **If the path is in `sdk/src/payments/...` and contains the directory `custom`:**
   - **Team:** `@example/quality`

4. **If the path is in `sdk/src/orders/...` or `sdk/tests/orders/...` and contains the directory `custom`:**
   - **Team:** `@example/sdk-tooling`

5. **If the path is in `sdk/src/orders/...` or `sdk/tests/orders/...` and contains the directory `generated`:**
   - **Team:** `@example/core`

6. **Default:**
   - **Team:** `@example/core`

---

### **Unresolved Alternatives**
- There may be additional factors (e.g., the presence of directories like `codecs` or `models`) that influence team assignment, but these are not consistently observed in the data.
- The rule for `sdk/tests/payments/...` paths with `generated` directories may occasionally conflict with other patterns (e.g., `H07`), suggesting potential exceptions or deeper contextual rules not captured here.

---

### **Guidance**
- Prioritize checking for `custom` or `generated` directories in specific subpaths.
- For `sdk/tests/payments/...`, the presence of `custom` or `generated` directories directly determines the team.
- For `sdk/src/payments/...`, the `custom` directory maps to `@example/quality`.
- For `sdk/src/orders/...` or `sdk/tests/orders/...`, the `custom` directory maps to `@example/sdk-tooling`, and `generated` maps to `@example/core`.
- If none of these conditions apply, default to `@example/core`.