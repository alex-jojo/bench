

```markdown
# Skill: W05 Work Order Processing Guide

## Application Procedure
1. **Identify Target**: Determine if the work order is for a *local target* (e.g., `output:treat_core`, `output:form_core`) or a *product/delivery* (e.g., `output:assemble_unit`, `delivered`). 
2. **Check Starting Stock**: Use `inspect` to confirm available outputs (e.g., `output:activate_joint`, `output:treat_core`). 
3. **Follow Dependency Chains**: Execute tools in sequence based on prerequisites. 
4. **Submit via Correct Tool**: Use `finish_work_order` for local targets; use `deliver` for product/delivery orders. 
5. **Verify Completion**: Use `inspect` after each step to confirm outputs and avoid irreversible failures.

---

## Conditional Rules

### 1. **Core Formation & Treatment**
- **`form_core` requires**:
  - `output:treat_core` (from starting stock or via `treat_core`)
  - `output:calibrate_bench` (from `calibrate_bench`)
- **`treat_core` requires no prerequisites** (directly usable from starting stock).  
- **If `treat_core` is present in starting stock**, skip `treat_core` and proceed to `form_core` (R02).

### 2. **Joint Processing**
- **`shape_joint` requires**:
  - `output:activate_joint` (from starting stock)
  - `output:form_core` (from `form_core`)
- **`activate_joint` requires no prerequisites** (directly usable from starting stock).  
- **If `output:activate_joint` is present**, skip `activate_joint` and proceed to `shape_joint` (R03).

### 3. **Assembly & Tuning**
- **`assemble_unit` requires**:
  - `output:shape_joint` (from `shape_joint`)
  - `output:calibrate_bench` (from `calibrate_bench`)
  - `output:form_core` (from `form_core`)
- **`tune_unit` requires**:
  - `output:assemble_unit` (from `assemble_unit`)
  - `output:calibrate_bench` (from `calibrate_bench`)
- **`assemble_unit` and `tune_unit` must be executed in sequence** (R05, R16).

### 4. **Packaging & Delivery**
- **`package_unit` requires**:
  - `output:tune_unit` (from `tune_unit`)
- **`deliver` requires**:
  - All outputs in the acceptance rule (e.g., `package_unit`, `calibrate_bench`, `assemble_unit`).
  - **No missing outputs** (e.g., `package_unit` is critical for delivery; omitting it causes rejection (R20).

### 5. **Submission Rules**
- **Use `finish_work_order`** for local targets (e.g., `output:treat_core`, `output:form_core`) if no additional outputs are required.  
- **Use `deliver`** for product/delivery orders only after all required outputs (e.g., `package_unit`, `assemble_unit`) are completed.  
- **Never use `deliver`** for local targets (R01, R02).

---

## Unresolved Cases

### 1. **Alternative Paths**
- **`form_core` may require `calibrate_bench`** in some configurations, but this is not universally confirmed (R11, R15).  
- **`assemble_unit` may require `shape_joint` or `tune_unit`** in other workflows, but this is untested (R14, R16).

### 2. **Resource Constraints**
- Efficiency varies with starting resources (e.g., work units). A single instance (e.g., 2 work units for `treat_core`) does not generalize to all scenarios (R01).

### 3. **Dependency Conflicts**
- **`calibrate_bench` may or may not be required** for `form_core` depending on context (R02 vs. R11).  
- **`package_unit` may be optional** in some delivery workflows, but its absence causes rejection in others (R20).

### 4. **Order Independence**
- **`calibrate_bench` must precede `tune_unit`** (R17), but its position relative to `assemble_unit` is untested.  
- **`shape_joint` may be optional** if `activate_joint` is present, but this is not confirmed (R04).

---

## Evidence-Ruled Out

- **`calibrate_bench` is unnecessary** for `treat_core` or `activate_joint` (R01, R03).  
- **Repeating completed operations** (e.g., `treat_core`) scraps the workpiece (R01).  
- **Using `deliver` instead of `finish_work_order`** fails for local targets (R01).  
- **Omitting `package_unit`** causes delivery rejection (R20).

---

## Preserved Alternatives

- **If `output:treat_core` is absent**, `form_core` may require `calibrate_bench` (R02).  
- **If `output:activate_joint` is absent**, `shape_joint` may require `calibrate_bench` (R04).  
- **If `package_unit` is absent**, `deliver` fails (R20).  
- **If `tune_unit` is absent**, `package_unit` fails (R18).

---

## Final Notes
This skill is derived from observed trajectories and cannot establish universal rules. Always verify prerequisites via `inspect`, and prioritize completing all required outputs before submission. Unresolved dependencies (e.g., `calibrate_bench` for `form_core`) may vary by context.
```