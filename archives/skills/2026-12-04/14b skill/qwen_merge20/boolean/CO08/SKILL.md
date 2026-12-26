

# Unified Skill for Path-to-Team Mapping

**Key Priority Order:**  
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly** `payments`, assign **@example/payments**. This overrides all other conditions.  
2. **Condition b**: If the path starts with `sdk/tests/` and **a** is false:  
   a. If the path contains `codecs` (fact **c**), assign **@example/quality** (H03).  
   b. If the path contains `models` (fact **e**), assign **@example/sdk-tooling** (H16).  
   c. If the path contains `generated`, `v2`, or ends with `.py` (facts **c**, **d**, **f**), assign **@example/quality** (H15) **unless** the file is under `sdk/src/` with `generated` and `v2` (H08), which maps to **@example/sdk-tooling**.  
   d. Default to **@example/core** if none of the above apply.  
3. **Other Conditions**: If **a** and **b** are false:  
   a. If the path contains `generated` and ends with `.py` (facts **c** and **f**), assign **@example/sdk-tooling** (H05).  
   b. If the path contains `v2` and `models` (facts **d** and **e**), assign **@example/payments** (H14).  
   c. If the path contains `models` (fact **e**) and is not under `sdk/tests/`, assign **@example/sdk-tooling** (H02).  
   d. Default to **@example/core** otherwise.  

---

### **Instance-Specific Guidance**  
- **@example/payments** is reserved for paths where `a` is true (e.g., `sdk/src/payments/` or `sdk/tests/payments/`).  
- **@example/sdk-tooling** is triggered by:  
  - `models` in `sdk/tests/` (H16),  
  - `generated` + `.py` (H05),  
  - `v2` + `models` (H14).  
- **@example/quality** applies to:  
  - `codecs` in any path (H03),  
  - `sdk/tests/` paths with `generated`, `v2`, or `.py` (H15),  
  - `sdk/tests/` paths without `models` (H16).  
- **@example/core** is the fallback for unclassified paths or when other rules are explicitly contradicted.  

---

### **Unresolved Conflicts**  
- **H11 vs. H15**: Paths under `sdk/tests/` with `generated`, `v2`, `models`, or `.py` may map to **@example/payments** (H11) or **@example/quality** (H15). Clarification is needed.  
- **H06 vs. H05**: `models` or `generated` in non-test paths may map to **@example/quality** (H06) or **@example/sdk-tooling** (H05).  
- **H07 vs. H15**: `sdk/tests/` paths with `generated`, `v2`, or `models` may map to **@example/core** (H07) or **@example/quality** (H15).  

**Default Action**: If unresolved, default to **@example/core** unless a higher-priority condition (e.g., `a`, `b`, or `c/f`) is explicitly met.