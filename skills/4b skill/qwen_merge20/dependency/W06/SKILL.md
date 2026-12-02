

```markdown
# Skill: W06 Work Order Execution

## Application Procedure

1. **Start with available outputs**: Begin with the starting_stock provided in the workpiece.
2. **Check target requirements**: Determine the specific deliverable (e.g., `output:treat_core`, `output:form_core`, `output:assemble_unit`, `output:package_unit`, or `product-vela`).
3. **Execute processing steps in order**: Follow the required sequence of tools based on the target, ensuring all prerequisites are met.
4. **Inspect after each step**: Use the `inspect` tool to verify available_outputs and operations completed.
5. **Submit when ready**: Use `finish_work_order` or `deliver` when the workpiece meets the acceptance criteria.

---

## Conditional Rules

### 1. **Target: `output:treat_core`**
- **Action**: Execute `treat_core`.
- **Condition**: No prerequisites required (as per R01, R02, R05).
- **Outcome**: Submit via `finish_work_order` after inspection confirms `output:treat_core` is available.

### 2. **Target: `output:form_core`**
- **Action**: Execute `form_core`.
- **Condition**: `output:treat_core` must be available (from starting_stock or prior step).
- **Outcome**: Submit via `finish_work_order` after inspection confirms `output:form_core` is available.

### 3. **Target: `output:assemble_unit`**
- **Action**: Execute `assemble_unit`.
- **Condition**: `output:form_core` and `output:shape_joint` must be available.
- **Outcome**: Submit via `finish_work_order` after inspection confirms all required outputs (including `output:activate_joint` from starting_stock).

### 4. **Target: `output:package_unit`**
- **Action**: Execute `package_unit`.
- **Condition**: `output:assemble_unit` and `output:form_core` must be available.
- **Outcome**: Submit via `deliver` after inspection confirms `output:package_unit` is available.

### 5. **Target: `product-vela`**
- **Action**: Execute `shape_joint`, `calibrate_bench`, and `assemble_unit`.
- **Condition**: `output:activate_joint` (from starting_stock) and `output:shape_joint` must be available.
- **Outcome**: Submit via `finish_work_order` after inspection confirms `output:shape_joint`, `output:calibrate_bench`, and `output:assemble_unit`.

### 6. **Target: `output:tune_unit`**
- **Action**: Execute `tune_unit`.
- **Condition**: `output:assemble_unit`, `output:form_core`, and `output:shape_joint` must be available.
- **Outcome**: Submit via `finish_work_order` after inspection confirms `output:tune_unit` is available.  
- **Note**: If `tune_unit` fails due to missing prerequisites (e.g., `output:calibrate_bench`), resolve by reordering or adding steps (R16, R17).

---

## Unresolved Cases

1. **Calibrate_bench Dependency**:
   - R06 and R08 require `calibrate_bench` for product-vela, but R01 and R02 do not mention it.  
   - **Uncertainty**: Is `calibrate_bench` strictly required for all targets, or is it optional in some cases?

2. **Package_Unit Requirement**:
   - R20 states that `package_unit` is required for delivery, but R05 and R09 omit it.  
   - **Uncertainty**: Is `package_unit` mandatory for all delivery targets, or is it optional in some scenarios?

3. **Shape_Joint Prerequisites**:
   - R04 and R05 indicate `shape_joint` requires `output:activate_joint`, but R12 and R14 suggest additional unobserved dependencies (e.g., calibration, sequencing).  
   - **Uncertainty**: Are there hidden prerequisites for `shape_joint` not explicitly stated in the tool definitions?

4. **Tune_Unit Prerequisites**:
   - R16 and R17 suggest `tune_unit` may require unobserved inputs (e.g., `output:assemble_unit` or `output:calibrate_bench`).  
   - **Uncertainty**: Are there additional inputs required for `tune_unit` beyond those explicitly stated?

5. **Form_Core and Assemble_Unit Conflicts**:
   - R02 and R05 require `form_core` for `assemble_unit`, but R01 and R02 suggest `form_core` is optional in some cases.  
   - **Uncertainty**: Are `form_core` and `assemble_unit` always dependent, or are there exceptions?

---

## Notes on Conflicts and Evidence

- **`treat_core` vs. `form_core`**: If the target is `output:treat_core`, `treat_core` alone suffices (R01). If the target is `output:form_core`, `form_core` must be executed after `treat_core` (R02, R05).
- **`assemble_unit` vs. `package_unit`**: `assemble_unit` is required for `tune_unit` and `product-vela`, but `package_unit` is explicitly required for delivery (R20).
- **`calibrate_bench`**: Required for `product-vela` (R06, R08) but not explicitly mentioned for other targets (R01, R02).

---

## Final Submission

- **Use `finish_work_order`** for local orders or **`deliver`** for product/delivery orders.
- **Do not retry failed steps** (e.g., `form_core` without `treat_core`), as this permanently scraps the workpiece.
- **Inspect after each step** to confirm outputs and operations.
```