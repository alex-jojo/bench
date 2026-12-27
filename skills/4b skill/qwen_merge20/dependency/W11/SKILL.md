

```markdown
# Work Order Execution Skill (Instance W11)

## Application Procedure
1. **Inspect available outputs** to determine required processing steps.
2. **Process tools** in sequence, ensuring all prerequisites are met.
3. **Submit via `finish_work_order`** when the target output is available.
4. **Use `deliver`** only if the target is a product delivery order and all required outputs are present.

## Conditional Rules

### 1. Target Output: `output:treat_core`
- **Action**: Execute `treat_core` directly.
- **Condition**: Starting stock contains no prior processing (as per R01).
- **Success**: Submit via `finish_work_order` after `treat_core` is completed.
- **Failure**: Re-processing `treat_core` is invalid (R20).

### 2. Target Output: `output:form_core`
- **Action**: Execute `form_core` after confirming `treat_core` is available.
- **Condition**: `treat_core` is present in starting stock (R02, R05).
- **Success**: Submit via `finish_work_order` after `form_core` is completed.
- **Failure**: Missing `treat_core` invalidates the process (R11).

### 3. Target Output: `output:assemble_unit`
- **Action**: Execute `form_core` first, then `assemble_unit`.
- **Condition**: `form_core` must be completed before `assemble_unit` (R05, R09).
- **Success**: Submit via `finish_work_order` after `assemble_unit` is completed.
- **Failure**: Missing `form_core` results in failure (R13).

### 4. Target Output: `output:shape_joint`
- **Action**: Execute `shape_joint` after `activate_joint` is available.
- **Condition**: `activate_joint` is pre-supplied (R03, R04).
- **Success**: Submit via `finish_work_order` after `shape_joint` is completed.
- **Failure**: Missing `activate_joint` invalidates the process (R12).

### 5. Target Output: `output:calibrate_bench`
- **Action**: Execute `calibrate_bench` directly.
- **Condition**: No prerequisites required (R06).
- **Success**: Submit via `finish_work_order` after completion.
- **Failure**: Missing prerequisites (e.g., `form_core`, `treat_core`) causes failure (R14).

### 6. Target Output: `output:package_unit`
- **Action**: Execute `package_unit` after `tune_unit` is completed.
- **Condition**: `tune_unit` must be available (R17, R19).
- **Success**: Submit via `deliver` after all outputs (e.g., `package_unit`, `tune_unit`) are present.
- **Failure**: Missing `tune_unit` invalidates the process (R17).

### 7. Target Output: `product-orion` (Product Delivery)
- **Action**: Execute `treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `package_unit` in sequence.
- **Condition**: All required outputs (`form_core`, `assemble_unit`, `package_unit`, `tune_unit`) must be present (R07, R08).
- **Success**: Submit via `deliver` after all outputs are available.
- **Failure**: Missing any required output (e.g., `package_unit`) results in rejection (R18, R19).

## Unresolved Cases
- **Conflict**: `form_core` vs. `treat_core` for `assemble_unit` (R05 vs. R11).  
  - **Resolution**: `form_core` is required for `assemble_unit`, but `treat_core` is not. Conflicts arise if `treat_core` is mistakenly used as a prerequisite.
- **Missing Dependency**: `shape_joint` may require an unobserved input (e.g., `assemble_unit`) not explicitly listed in tool descriptions (R12).
- **Tool Order**: `calibrate_bench` may be reordered relative to `shape_joint` without affecting the outcome, but this is untested (R07).
- **Reprocessing**: Re-processing `treat_core` is invalid, but the system may accept pre-existing outputs without explicit processing (R20).

## Key Constraints
- **Single-Use Processing**: Repeating completed operations scraps the workpiece (R01, R11).
- **Submission Rules**:  
  - Use `finish_work_order` for local/product targets.  
  - Use `deliver` only if all required outputs are present (R07, R19).
- **Starting Stock**: Pre-available outputs (e.g., `treat_core`, `activate_joint`) are not reprocessed (R20).

## Notes
- **Pre-existing Outputs**: Always check starting_stock before processing.  
- **Inspection**: Mandatory to confirm outputs and prerequisites (R02, R06).  
- **Work Units**: Insufficient units invalidate processing attempts (R01).
```