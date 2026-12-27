

```markdown
# Skill: Product Assembly and Submission Workflow

## Application Procedure
1. **Start with available outputs**: Begin with all pre-supplied starting_stock outputs.
2. **Process required steps in order**: Execute tools in a sequence that satisfies the target output's acceptance rules.
3. **Verify outputs via inspection**: Use `inspect` to confirm all required intermediate outputs are available before submission.
4. **Submit via `finish_work_order`**: Only submit when the target output(s) are confirmed in `available_outputs`.

---

## Conditional Rules

### 1. **Target Output Requirements**
- **`output:calibrate_bench`**:
  - Required if the target is `output:calibrate_bench`.
  - Execute `calibrate_bench` directly if available in starting_stock.
  - **Unresolved**: Whether `calibrate_bench` is strictly required or optional.

- **`output:treat_core`**:
  - Directly produced by `treat_core` if available in starting_stock.
  - Required for `form_core` (R02) and `activate_joint` (R12).

- **`output:form_core`**:
  - Requires `treated_core` (from starting_stock or `treat_core`).
  - Execute `form_core` if `treated_core` is available.

- **`output:activate_joint`**:
  - Requires `calibrate_bench` and `treat_core` (R12).
  - Execute after `form_core` (R03) and `treat_core`.

- **`output:shape_joint`**:
  - Required for `assemble_unit` (R14).
  - Execute if `treat_core` is available (R04).

- **`output:assemble_unit`**:
  - Required for product-solis (R18) and product-luma (R19).
  - Requires `shape_joint` (R14).

- **`output:package_unit`**:
  - Required for product-solis (R18) and product-luma (R19).
  - Execute after `assemble_unit`.

- **`output:tune_unit`**:
  - Requires `calibrated_fixture` (from `calibrate_bench`) (R07).
  - Optional if `tune_unit` is pre-supplied (R10).

### 2. **Submission Rules**
- **`finish_work_order`**:
  - Only valid when the target output is confirmed in `available_outputs`.
  - Requires all outputs in the target's acceptance rule (R05, R18).
- **`deliver`**:
  - Valid only when the workpiece meets the target criteria (R04, R08).
  - Requires all outputs in the product's acceptance rule (R05, R18).

### 3. **Inspection and Failure Handling**
- **`inspect`**:
  - Mandatory before submission to verify all required outputs.
  - Reports `episode_completed_operations` and `available_outputs`.
- **Failure Handling**:
  - If a tool fails (e.g., `form_core` due to missing prerequisites), the workpiece is permanently scrapped (R11).
  - Failed submissions are evidence against the observed case only (R01).

---

## Resolved Cases
- **Direct Output Production**: `treat_core` (R01), `calibrate_bench` (R06), `tune_unit` (R07) can be executed directly if prerequisites are met.
- **Sequence Requirements**:
  - `treat_core → form_core → activate_joint` (R03).
  - `treat_core → form_core → shape_joint → assemble_unit → package_unit` (R05, R10).
- **Mandatory Steps**:
  - `assemble_unit` and `package_unit` are required for product-solis (R18) and product-luma (R19).
  - `calibrate_bench` is required for `activate_joint` (R12).

---

## Unresolved Cases
1. **Calibrate_bench Requirement**: Whether `calibrate_bench` is strictly required for `activate_joint` (R12) or optional (R01).
2. **Alternative Paths**: Whether `assemble_unit` or `package_unit` can be bypassed in some scenarios (R18, R19).
3. **Inspection Necessity**: Whether `inspect` is strictly required before submission (R01) or if submission can bypass it in some cases.
4. **Prerequisite Conflicts**: Whether `tune_unit` requires additional inputs (R15) or if `calibrate_bench` is the sole prerequisite.
5. **Tool Redundancy**: Whether tools like `shape_joint` or `treat_core` can be omitted in certain workflows (R04, R10).

---

## Notes
- **Single-Use Processing**: Each tool is single-use; reusing completed operations scraps the workpiece (R01).
- **Work Unit Constraints**: Failed attempts consume work units, but successful processing does not (R01).
- **Acceptance Rules**: Product orders require all outputs in their acceptance rules (R05, R18).
- **Legal Operations**: Independent legal operations can be reordered (R01).

```