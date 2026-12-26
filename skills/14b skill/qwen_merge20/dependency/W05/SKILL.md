

# Synthesized Skill: Ordered Processing for Target Output Production

## Application Procedure

1. **Inspect Initial State**  
   Use `inspect` to confirm available outputs and remaining work units. Check `starting_stock` to identify pre-existing outputs.

2. **Determine Target Requirements**  
   Identify the target (e.g., `output:treat_core`, `product-vela`, `deliver`) and its acceptance criteria. For example:
   - `product-vela`: Requires `form_core`, `treat_core`, and `calibrate_bench`.
   - `deliver`: Requires `package_unit` and all intermediate outputs (e.g., `assemble_unit`, `tune_unit`).

3. **Execute Processing in Order of Prerequisites**  
   Follow the strict sequence of operations based on observed dependencies:
   - **Calibrate Bench** (`calibrate_bench`) must be executed **before** any joint or core processing to avoid fixture state corruption.
   - **Core Treatment** (`treat_core`) → **Form Core** (`form_core`) → **Activate Joint** (`activate_joint`) → **Shape Joint** (`shape_joint`) → **Assemble Unit** (`assemble_unit`) → **Tune Unit** (`tune_unit`) → **Package Unit** (`package_unit`).
   - **Deliver** requires all outputs from the above sequence, including `package_unit`.

4. **Verify Outputs with Inspection**  
   After each critical step, use `inspect` to confirm output availability and rule out missing prerequisites (e.g., `assemble_unit` must be complete before `tune_unit`).

5. **Submit via Appropriate Tool**  
   Use `finish_work_order` for local targets (e.g., `output:treat_core`) or `deliver` for product delivery. Ensure all required outputs are present before submission.

---

## Conditional Rules

### Target-Specific Requirements
- **`output:treat_core`**: Directly execute `treat_core` if `starting_stock` has no prior processing. No prerequisites required.
- **`output:form_core`**: Requires `output:treat_core` as input (observed in R02).
- **`output:shape_joint`**: Requires `output:activate_joint` (R12).
- **`output:assemble_unit`**: Requires `output:form_core` and `output:shape_joint` (R13, R14).
- **`output:tune_unit`**: Requires `output:assemble_unit` (R16).
- **`output:package_unit`**: Requires `output:tune_unit` (R18).
- **`product-vela`**: Requires `form_core`, `treat_core`, and `calibrate_bench` (R06).
- **`deliver`**: Requires `package_unit` and all intermediate outputs (R19, R20).

### Prerequisite Constraints
- **`calibrate_bench`**: Must be executed **before** joint or core processing (R15). Running it after other steps causes irreversible failure.
- **`form_core`**: Fails if `treat_core` is incomplete or if other untested prerequisites (e.g., calibration) are missing (R11).
- **`shape_joint`**: Fails without `activate_joint` (R12).
- **`assemble_unit`**: Fails without `form_core` and `shape_joint` (R13, R14).
- **`tune_unit`**: Fails without `assemble_unit` (R16). May require additional untested prerequisites (R17).
- **`package_unit`**: Fails without `tune_unit` (R18). May require other untested outputs (e.g., `calibrate_bench`).

### Resource Constraints
- **Single-Use Processing**: Repeating a completed operation (e.g., `form_core`) permanently scrapps the workpiece (R01, R15).
- **Work Units**: Each processing step consumes 1 work unit. Ensure sufficient units remain before executing critical steps (e.g., `package_unit`).

---

## Unresolved Cases

1. **Alternative Sequences**:  
   - Could `calibrate_bench` be executed after joint/core processing if the fixture is reinitialized? (R15)
   - Could `form_core` bypass `treat_core` in some cases? (R02, R11)

2. **Unconfirmed Prerequisites**:  
   - `tune_unit` may require additional outputs (e.g., `calibrate_bench`, `package_unit`) not tested in this instance (R16, R17).
   - `product-vela` may require `assemble_unit` or `tune_unit` in addition to its stated prerequisites (R06, R19).

3. **Generalization Limits**:  
   - This skill assumes dependencies observed in this instance (e.g., `assemble_unit` → `tune_unit`) apply universally. Other configurations may have different rules.
   - Starting_stock variations (e.g., pre-existing `form_core`) may reduce required steps but are not explicitly tested here.

---

## Example Workflow for `deliver`

1. **Calibrate Bench** (`calibrate_bench`)  
2. **Treat Core** (`treat_core`)  
3. **Form Core** (`form_core`)  
4. **Activate Joint** (`activate_joint`)  
5. **Shape Joint** (`shape_joint`)  
6. **Assemble Unit** (`assemble_unit`)  
7. **Tune Unit** (`tune_unit`)  
8. **Package Unit** (`package_unit`)  
9. **Deliver** (`deliver`)  

*Ensure all outputs are confirmed via `inspect` before submission.*