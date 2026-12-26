

```markdown
# W07 Product Assembly and Delivery Skill

## Application Procedure
1. **Inspect** to verify available outputs from `starting_stock` and determine missing prerequisites.
2. **Execute required processing steps** in the correct order, prioritizing dependencies:
   - `treat_core` → `form_core` (if not pre-existing)
   - `activate_joint` → `shape_joint` (if not pre-existing)
   - `assemble_unit` (requires `form_core`, `shape_joint`, and `treat_core`)
   - `tune_unit` (requires `assemble_unit`)
   - `calibrate_bench` (requires `assemble_unit` and `tune_unit`)
   - `package_unit` (requires `tune_unit` and `calibrate_bench`)
3. **Inspect** again to confirm all required outputs are available.
4. Use `finish_work_order` for local targets or `deliver` for product delivery once all acceptance rule outputs are met.

---

## Conditional Rules

### Prerequisite Dependencies
- **`form_core`** requires `treat_core` (pre-existing or processed first).
- **`shape_joint`** requires `activate_joint` (pre-existing or processed first).
- **`assemble_unit`** requires:
  - `form_core`
  - `shape_joint`
  - `treat_core`
- **`tune_unit`** requires `assemble_unit` (must be completed before tuning).
- **`calibrate_bench`** requires:
  - `assemble_unit`
  - `tune_unit`
- **`package_unit`** requires:
  - `tune_unit`
  - `calibrate_bench`
- **`deliver`** requires:
  - `form_core`
  - `shape_joint`
  - `assemble_unit`
  - `tune_unit`
  - `calibrate_bench`
  - `package_unit`

### Optimization Constraints
- **Single-use processing**: Repeating a completed operation scrapes the workpiece.
- **Work unit efficiency**: Minimize calls by reusing available outputs and avoiding redundant steps.
- **Submission timing**: Only submit when all acceptance rule outputs are confirmed via `inspect`.

---

## Unresolved Cases

### Uncertain Dependencies
- **`calibrate_bench`** may require `package_unit` as a prerequisite (not tested in this instance).
- **`tune_unit`** might depend on `package_unit` in alternate configurations (unconfirmed).
- **`form_core`** could require `calibrate_bench` in some workflows (not validated here).

### Conflicting Evidence
- **`treat_core`** can be produced directly (R01) but may require `form_core` in other contexts (R11).
- **`assemble_unit`** may or may not require `calibrate_bench` depending on acceptance rules (R05 vs. R14).

### Exceptions
- **Starting_stock overrides**: Pre-existing outputs (e.g., `form_core`, `treat_core`) eliminate the need for prior processing.
- **Alternative sequences**: Independent operations (e.g., `tune_unit` before `calibrate_bench`) may be valid but untested.

---

## Notes
- **Failed submissions** (e.g., `publication_rejected`, `candidate_void`) indicate missing prerequisites. Always inspect outputs before submission.
- **Irreversible actions**: Repeating a step after failure ends the order. Prioritize inspection and planning.
- **Tool reuse**: Use `inspect` to confirm output availability before executing new steps.
```