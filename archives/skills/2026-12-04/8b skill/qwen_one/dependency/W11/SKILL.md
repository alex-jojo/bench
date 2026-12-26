

### Reusable Skill: Sequential Processing with Inspection and Submission

**Supported Rules:**
1. **Initial Inspection:** Begin with `inspect` to identify available outputs and starting stock. This ensures alignment with the work order's initial state and prerequisites.
2. **Prerequisite-Driven Processing:** Execute processing steps only if their prerequisites are met (e.g., `form_core` requires `treat_core` if not already present in starting stock). Avoid reprocessing completed operations (e.g., `R20` failed due to reprocessing `treat_core`).
3. **Ordered Dependency Chain:** Process steps in a sequence that respects dependencies. For example:
   - `treat_core` → `form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver` (as seen in `R08` and `R09`).
   - Use `inspect` after each step to verify outputs (e.g., `R01`, `R02`, `R03`, `R04`).
4. **Submission Condition:** Submit via `finish_work_order` or `deliver` only when all required outputs are present. For product orders, ensure all outputs in the acceptance rule are completed (e.g., `R08` required 7 outputs before delivery).
5. **Avoid Redundancy:** Skip steps if inputs are already available (e.g., `R02` used pre-existing `treat_core` to directly form the core).

**Unresolved Cases:**
- **Ambiguity in Prerequisites:** Some steps (e.g., `package_unit` in `R16`) failed due to missing prerequisites, highlighting the need for explicit dependency checks. This could be resolved by explicitly listing prerequisite outputs in the skill.
- **Optimal Call Efficiency:** Trajectories like `R05` and `R06` show varying call counts, suggesting that the order of steps (e.g., `calibrate_bench` vs. `tune_unit`) may affect efficiency. Further analysis could refine the sequence for minimal calls.

**Example Application:**
For a work order requiring `output:assemble_unit`, the skill would:
1. Inspect starting stock (e.g., `treat_core` already present).
2. Form core (`form_core`), then assemble (`assemble_unit`).
3. Inspect outputs to confirm `assemble_unit` is ready.
4. Submit via `finish_work_order` or `deliver` if delivery is required.

This skill balances efficiency, dependency management, and error prevention, ensuring compliance with the instance's fixed rules.