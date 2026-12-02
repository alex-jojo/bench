

```markdown
# Skill: W04 Production Workflow for Product-Luma and Delivery

## Application Procedure
1. **Inspect Starting Stock**: Verify which outputs (e.g., `form_core`, `treat_core`, `calibrate_bench`) are pre-present. Use `inspect` to confirm available outputs and remaining work units.
2. **Execute Core Processing**:
   - If `form_core` is missing, run `form_core` (consumes 1 work unit).
   - If `treat_core` is missing, run `treat_core` (consumes 1 work unit).
3. **Execute Joint Processing**:
   - Run `activate_joint` (requires `form_core` and `treat_core`).
   - Run `shape_joint` (requires `activate_joint` output).
4. **Execute Unit Processing**:
   - Run `assemble_unit` (requires `shape_joint` and pre-existing `form_core`, `treat_core`).
   - Run `tune_unit` (requires `calibrate_bench`; if missing, run `calibrate_bench` first).
5. **Finalize Product**:
   - Run `package_unit` (requires `assemble_unit` and `tune_unit`).
6. **Submit**:
   - Use `finish_work_order` for product-luma if all required outputs (`form_core`, `treat_core`, `activate_joint`, `shape_joint`, `tune_unit`, `assemble_unit`) are present.
   - Use `deliver` for delivery if `package_unit` is also present.

---

## Conditional Rules

### Core Processing
- **`form_core`** is required if not in starting_stock. Skipping it results in failure.
- **`treat_core`** is required if not in starting_stock. Skipping it results in failure.

### Joint Processing
- **`activate_joint`** requires `form_core` and `treat_core` to be completed. Missing either causes irreversible failure.
- **`shape_joint`** requires `activate_joint` output. Skipping it blocks `assemble_unit`.

### Unit Processing
- **`assemble_unit`** requires `shape_joint` and pre-existing `form_core`/`treat_core`. Missing `shape_joint` causes failure.
- **`tune_unit`** requires `calibrate_bench` (if not in starting_stock, run `calibrate_bench` first).

### Finalization
- **`package_unit`** requires `assemble_unit` and `tune_unit`. Skipping it blocks delivery.
- **`deliver`** requires all outputs from `product-solis` (including `package_unit`). Missing any causes rejection.

---

## Unresolved Cases
- **Dependency Ambiguity**: Some tools (e.g., `tune_unit`, `package_unit`) may have unobserved prerequisites (e.g., `calibrate_bench` is explicitly required for `tune_unit`, but others may exist).
- **Order Flexibility**: While dependencies are linear (e.g., `form_core` → `treat_core` → `activate_joint`), the public rules allow reordering of independent operations. This skill assumes the observed sequence for minimal calls.
- **Starting Stock Variability**: If `form_core`, `treat_core`, or `calibrate_bench` are pre-present, they may bypass earlier steps, but this depends on the specific target (e.g., `product-luma` vs. `deliver`).

---

## Constraints
- **Single-Use Processing**: Repeating any step (e.g., re-running `form_core`) permanently scrapps the workpiece.
- **Work Unit Limit**: Each step consumes 1 work unit. If work units are insufficient, the final step may fail silently (e.g., `tune_unit` may complete but not contribute to acceptance).
- **Submission Rules**: 
  - `finish_work_order` is used for product-luma (requires `assemble_unit`).
  - `deliver` is used for delivery (requires `package_unit`).
```