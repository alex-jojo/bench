

**Skill: Process Required Output with Dependencies and Submit**

**Rules:**
1. **Inspect First**: Begin by inspecting the workpiece to confirm available outputs and prerequisites.
2. **Process Missing Output**: If the required output is not in the starting stock, execute the corresponding tool (e.g., `treat_core`, `form_core`) to generate it.
3. **Verify Availability**: After processing, re-inspect to confirm the output is available.
4. **Submit Correctly**: Use `finish_work_order` for local/product targets or `deliver` for delivery orders once all required outputs are met.

**Applicability:**
- **Dependencies**: If the target output depends on other outputs (e.g., `assemble_unit` requires `form_core` and `treat_core`), ensure those are processed first if not present.
- **Reusability**: Reuse already available outputs from the starting stock or prior steps.
- **Failure Handling**: If a tool fails due to missing prerequisites (e.g., reprocessing an already spent operation), the work order is scrapped.

**Unresolved Cases:**
- **Counterexamples**: Trajectories where incorrect tool order or missing dependencies lead to failure (e.g., R11, R15).
- **Ambiguity**: When multiple tools could theoretically apply but depend on unresolved prerequisites.

**Examples from Trajectories:**
- **R01**: `inspect` → `treat_core` → `inspect` → `finish_work_order`.
- **R05**: `inspect` → `form_core` → `assemble_unit` → `inspect` → `finish_work_order`.
- **R08**: Sequential processing of `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, then `deliver`.

**Conclusion:**  
This skill ensures minimal calls by inspecting first, processing required outputs, and submitting only when all dependencies are satisfied. It handles dependencies and failures by adhering to tool-specific rules and reusing available resources.