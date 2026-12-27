

To determine the correct team for a given file path, we apply the following structured logic based on the provided sources and conditions:

---

### **Team Assignment Logic**

1. **Check Condition a (Payments Directory)**  
   - If the path starts with `sdk/src/payments/...` or `sdk/tests/payments/...`, the team is **`@example/payments`**.  
   - This is the **highest priority** condition and overrides all others if met.

2. **Check Condition b (Tests Directory)**  
   - If the path starts with `sdk/tests/` **but the next directory is not `payments`**, the team is **`@example/core`** unless other conditions override it.  
   - However, in cases where `generated`, `v2`, or `models` are present in deeper directories, the team may be **`@example/quality`** (as seen in H06).

3. **Check Condition c (Generated Directory)**  
   - If the path contains a `generated` directory at any depth, the team is **`@example/sdk-tooling`**.

4. **Check Condition d (v2 Directory)**  
   - If the path contains a `v2` directory, the team is **`@example/core`**.

5. **Check Condition e (Models Directory)**  
   - If the path contains a `models` directory, the team is **`@example/core`**.

6. **Check Condition f (Python File)**  
   - If the filename ends with `.py`, the team is **`@example/core`**.

7. **Default**  
   - If none of the above conditions apply, the default team is **`@example/core`**.

---

### **Key Observations from Sources**

- **Condition a takes precedence** when the path starts with `sdk/src/payments/...` or `sdk/tests/payments/...`, regardless of other conditions.
- **Condition b** (path starts with `sdk/tests/`) is overridden by `generated`, `v2`, or `models` if present in deeper directories.
- **Condition c (generated)** and **d (v2)** are evaluated after `sdk/tests/` if condition a is not met.
- **Condition e (models)** and **f (py file)** are used as fallbacks if no other conditions apply.

---

### **Final Skill: Team Assignment Procedure**

```markdown
If the path starts with `sdk/src/payments/...` or `sdk/tests/payments/...`:
  - Team: `@example/payments`

Else if the path starts with `sdk/tests/` and the next directory is not `payments`:
  - If the path contains `generated`, `v2`, or `models` at any depth:
    - Team: `@example/quality`
  - Else if the filename ends with `.py`:
    - Team: `@example/core`
  - Else:
    - Team: `@example/core`

Else if the path contains `generated` at any depth:
  - Team: `@example/sdk-tooling`

Else if the path contains `v2` or `models` at any depth:
  - Team: `@example/core`

Else if the filename ends with `.py`:
  - Team: `@example/core`

Else:
  - Team: `@example/core`
```

---

### **Instance-Specific Guidance**

- **Always prioritize condition a** when the path starts with `sdk/src/payments/...` or `sdk/tests/payments/...`.
- **Condition b** (path starts with `sdk/tests/`) is only valid if the next directory is not `payments`.
- **Condition c (generated)** and **d (v2)** are evaluated **after** condition a and b.
- **Condition e (models)** and **f (py file)** are used as fallbacks if no other conditions apply.

This skill ensures consistent and accurate team assignment based on the provided conditions and feedback from the sources.