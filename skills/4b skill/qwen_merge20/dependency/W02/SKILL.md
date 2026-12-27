

```markdown
# Work Order Processing Skill (Instance W02)

## Application Procedure
1. **Start with available outputs**: Begin with `starting_stock` and apply required processing tools in sequence to achieve the target deliverable.
2. **Use `inspect`**: Confirm available outputs and completed operations before proceeding.
3. **Submit when ready**: Use `finish_work_order` or `deliver` based on the target's acceptance rules.
4. **Reuse outputs**: Reuse previously generated outputs to minimize calls and work units.

---

## Conditional Rules

### 1. **Treat Core Target**
- **When**: Target is `output:treat_core`.
- **Action**: Directly apply `treat_core` if available in `starting_stock`.
- **Exception**: If `treat_core` is not in `starting_stock`, no prior steps (e.g., `form_core`, `shape_joint`) are required, as the trajectory confirms direct application suffices.

### 2. **Form Core Target**
- **When**: Target is `output:form_core`.
- **Action**: Apply `form_core` if `output:treat_core` is available in `starting_stock` or previously generated.
- **Exception**: If `treat_core` is not available, this step cannot be completed (e.g., in R11, `form_core` failed due to missing prerequisite).

### 3. **Activated Joint Target**
- **When**: Target is `output:activate_joint`.
- **Action**: Directly apply `activate_joint` if available in `starting_stock` (R03).
- **Exception**: If `activate_joint` is not in `starting_stock`, it must be generated via `activate_joint` tool.

### 4. **Shaped Joint Target**
- **When**: Target is `output:shape_joint`.
- **Action**: Apply `shape_joint` if `output:activate_joint` is available (R04).
- **Exception**: If `activate_joint` is missing, this step cannot be completed.

### 5. **Product-Luma Target**
- **When**: Target is `product-luma`.
- **Action**: Complete sequence: `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit`.
- **Exception**: All outputs in the acceptance rule must be present. Missing any (e.g., `assemble_unit`) results in rejection (R18).

### 6. **Product-Nova Target**
- **When**: Target is `product-nova`.
- **Action**: Complete sequence: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit`.
- **Exception**: Pre-existing `form_core`, `calibrate_bench`, and `treat_core` can be reused (R07).
- **Unresolved**: Whether `tune_unit` is strictly required or if `assemble_unit` alone suffices remains unverified.

### 7. **Calibrated Fixture Target**
- **When**: Target is `output:calibrate_bench`.
- **Action**: Directly apply `calibrate_bench` if available in `starting_stock` (R06).
- **Exception**: No prior steps required, as the target only needs `output:calibrate_bench`.

### 8. **Package Unit Target**
- **When**: Target is `output:package_unit`.
- **Action**: Apply `package_unit` if `output:tune_unit` is available (R17).
- **Exception**: If `tune_unit` is missing, this step cannot be completed.

### 9. **Delivery Target**
- **When**: Target is `deliver` or `finish_work_order`.
- **Action**: Submit when all required outputs in the acceptance rule are present.
- **Exception**: Failed submissions (e.g., `publication_rejected`) indicate missing outputs or unmet criteria (R18, R20).

---

## Unresolved Cases

1. **Product-Nova Reordering**: Could `calibrate_bench` or `tune_unit` be reordered relative to `form_core` without affecting success? No evidence confirms or denies this.
2. **Tune Unit Dependency**: Is `tune_unit` strictly required for `product-nova` or can it be omitted if `assemble_unit` is sufficient?
3. **Form Core Prerequisite**: In R11, `form_core` failed due to missing `treated_core`. Is `treated_core` always required, or can `form_core` be bypassed in other cases?
4. **Assembly Unit Dependencies**: Does `assemble_unit` require `calibrate_bench` in addition to `form_core` and `shape_joint`? The trajectory shows failure when `shape_joint` is missing (R14), but this is not universally confirmed.
5. **Delivery Acceptance Rules**: What additional outputs or conditions are required for `deliver` to succeed beyond those explicitly listed in the acceptance rule?

---

## Key Constraints

- **Single-Use Processing**: Repeating completed operations or missing prerequisites permanently scraps the workpiece.
- **Work Units**: Use only available work units; failed attempts consume calls without effect.
- **Inspection**: Use `inspect` to confirm available outputs and completed operations before submission.
```