

```markdown
# Work Order Processing Skill

## Application Procedure
1. **Inspect** the workpiece to determine available outputs and starting stock.
2. **Identify required outputs** for the target (e.g., `output:assemble_unit`, `output:package_unit`, etc.).
3. **Apply processing tools** in the correct order, ensuring all prerequisites are met.
4. **Submit** via `finish_work_order` or `deliver` once all acceptance criteria are satisfied.

---

## Conditional Rules

### 1. **treat_core** and `form_core`
- **If** `output:treat_core` is in starting stock:  
  - Execute `form_core` to produce `output:form_core`.  
- **If** `output:treat_core` is not present:  
  - **Fail** (as per trajectory evidence, `treat_core` is a prerequisite for `form_core` in some cases).

### 2. **activate_joint** and `shape_joint`
- **If** `output:activated_joint` is in starting stock:  
  - Execute `shape_joint` to produce `output:shape_joint`.  
- **If** `output:activated_joint` is not present:  
  - **Fail** (as per trajectory, `shape_joint` requires `activated_joint`).

### 3. **calibrate_bench**
- **Always execute** `calibrate_bench` if the target requires `output:calibrate_bench` (e.g., product-luma acceptance rules).  
- **If** `output:calibrate_bench` is in starting stock:  
  - Skip `calibrate_bench` if it is not required by the target.

### 4. **assemble_unit**
- **Requires** `output:form_core`, `output:activated_joint`, and `output:calibrate_bench`.  
- **If** any of these are missing:  
  - **Fail** (as per trajectory, `assemble_unit` fails without these outputs).

### 5. **package_unit**
- **Requires** `output:assemble_unit` and `output:treat_core`.  
- **If** either is missing:  
  - **Fail** (as per trajectory, `package_unit` is required for delivery acceptance).

### 6. **tune_unit**
- **Requires** `output:treated_core`, `output:activated_joint`, `output:form_core`, and `output:shape_joint`.  
- **If** any of these are missing:  
  - **Fail** (as per trajectory, `tune_unit` fails without these outputs).

### 7. **finish_work_order** or `deliver`
- **Use** `finish_work_order` for local/product targets.  
- **Use** `deliver` for delivery targets.  
- **Only submit** if all acceptance criteria are met (e.g., all required outputs are present).

---

## Resolved Cases
- **treat_core** is required for `form_core` in some cases.  
- **calibrate_bench** is required for product-luma acceptance.  
- **assemble_unit** requires `form_core`, `activated_joint`, and `calibrate_bench`.  
- **package_unit** is required for delivery acceptance.  
- **shape_joint** requires `activated_joint`.  

---

## Unresolved Cases
- Whether **calibrate_bench** is strictly necessary for product-luma acceptance (untested in some trajectories).  
- Whether **tune_unit** requires additional inputs beyond `treated_core`, `activated_joint`, `form_core`, and `shape_joint`.  
- Whether **assemble_unit** can be skipped in some scenarios (untested).  
- Whether **package_unit** can be skipped if the product meets alternative acceptance criteria (untested).  

---

## Key Constraints
- **Single-use** processing: Repeating completed operations scraps the workpiece.  
- **Minimum calls**: Prioritize direct steps (e.g., `form_core` when `treat_core` is present).  
- **Submission**: Only use `finish_work_order` or `deliver` when all required outputs are confirmed via inspection.  
- **Failure**: If a tool fails, the workpiece is scrapped and the order ends.  

This skill ensures minimal calls, correct tool order, and adherence to acceptance rules while addressing both tested and untested scenarios.
```