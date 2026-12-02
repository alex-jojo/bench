

```markdown
# Synthesized Skill: Modular Assembly & Delivery Workflow for Product Targets

## Application Procedure
1. **Inspect Initial State**  
   Use `inspect` to confirm `available_outputs` and starting_stock. Identify required target outputs (e.g., `product-luma`, `product-vela`, `output:treat_core`, etc.).

2. **Execute Required Processing Steps**  
   Follow dependency chains to generate target outputs, prioritizing minimal calls:
   - For **`output:treat_core`**: Directly execute `treat_core` if no prerequisites exist (confirmed in R01).
   - For **`output:form_core`**: Execute `form_core` if absent in starting_stock (R02).
   - For **`output:shape_joint`**: Ensure `output:activate_joint` is available before running `shape_joint` (R12).
   - For **`output:assemble_unit`**: Confirm prerequisites like `form_core`, `treat_core`, and `shape_joint` are available (R13).
   - For **`output:calibrate_bench`**: Requires unconfirmed prerequisites (e.g., `form_core`, `treat_core`, or other untested steps) (R14, R15).
   - For **`output:tune_unit`**: Ensure `assemble_unit`, `package_unit`, and other untested dependencies are complete (R16).
   - For **`output:package_unit`**: Requires unconfirmed prerequisites (e.g., `tune_unit`, `calibrate_bench`) (R17).

3. **Verify Completion**  
   Use `inspect` to confirm all required outputs are in `available_outputs`. Ensure no irreversible failures (e.g., repeated operations).

4. **Submit**  
   - For **local targets** (e.g., `output:treat_core`): Use `finish_work_order`.
   - For **product delivery**: Use `deliver` only after all acceptance rule outputs are present (e.g., `package_unit`, `tune_unit`, `calibrate_bench`) (R08, R20).

---

## Conditional Rules

### Direct Output Production
- **`treat_core`** → `finish_work_order` (no prerequisites, R01).
- **`form_core`** → Required if absent in starting_stock (R02).
- **`shape_joint`** → Requires `activate_joint` (R12).
- **`assemble_unit`** → Requires `form_core`, `treat_core`, and `shape_joint` (R13).
- **`calibrate_bench`** → Requires unconfirmed prerequisites (R14, R15).
- **`package_unit`** → Requires unconfirmed prerequisites (R17).

### Product-Specific Chains
- **`product-luma`**  
  - Required steps: `form_core`, `assemble_unit` (R05).  
  - Optional: `treat_core` (preloaded, R05).  
  - **Unresolved**: May require `package_unit` or `tune_unit` (R18, R19).

- **`product-vela`**  
  - Required steps: `shape_joint`, `assemble_unit`, `calibrate_bench` (R06).  
  - **Unresolved**: May require `package_unit` or `tune_unit` (R06, R19).

- **Delivery**  
  - Required steps: `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit` (R08, R20).  
  - **Unresolved**: `package_unit` may be mandatory (R17, R20).

---

## Unresolved Cases
- **`calibrate_bench`**: Exact prerequisites are unconfirmed (R14, R15).
- **`package_unit`**: Whether it is a mandatory prerequisite for delivery (R17, R20).
- **`tune_unit`**: Whether `package_unit` is a prerequisite (R16).
- **`product-luma`/`product-vela`**: Whether additional steps like `tune_unit` or `package_unit` are required (R18, R19).
- **Order Flexibility**: Reordering independent steps (e.g., `calibrate_bench` before `assemble_unit`) may be valid but untested (R06, R09).

---

## Constraints
- **Single-Use Processing**: Repeating a completed step (e.g., `form_core`) scrapps the workpiece.
- **Submission Requirements**: All outputs in the acceptance rule must be present (e.g., `deliver` requires `package_unit`, `tune_unit`).
- **Resource Limits**: Work units are finite; prioritize steps that avoid unnecessary calls (e.g., reuse `treat_core` if preloaded).
```