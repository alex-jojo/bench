

### Skill: Sequential Processing with Dependency Verification

**Supported Rules:**
1. **Initial Inspection:** Begin with `inspect` to identify available outputs and determine prerequisites.
2. **Prerequisite-Driven Processing:** Execute required tools in the order dictated by dependencies (e.g., `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`).
3. **Verification After Each Step:** Use `inspect` post-processing to confirm outputs are available before proceeding.
4. **Submission:** Once the target output is achieved, use `finish_work_order` or `deliver` (depending on the task) to complete the order.

**Applicability:**
- **Direct Tasks:** If the target output is already in the starting stock (e.g., `activate_joint` in R03), proceed directly to submission.
- **Multi-Step Tasks:** For complex outputs (e.g., `assemble_unit` in R05), follow the sequence of prerequisite steps to ensure all dependencies are met.
- **Error Handling:** If a step fails due to missing prerequisites (e.g., R11, R12), re-evaluate the starting stock and adjust the sequence accordingly.

**Unresolved Cases:**
- **Ambiguity in Dependencies:** Some tasks (e.g., R19) may require additional steps (like `calibrate_bench`) not explicitly tied to the target output, necessitating further inspection to determine if they are required.
- **Optimal Call Efficiency:** While the skill minimizes calls by verifying prerequisites, some trajectories (e.g., R05) use all necessary steps regardless of efficiency, leaving room for optimization in future instances.

**Example Workflow:**
1. **Inspect** to check starting stock.
2. If the target output is missing, perform required steps in dependency order (e.g., `treat_core`, `form_core`, `activate_joint`, etc.).
3. **Inspect** after each step to confirm success.
4. **Submit** via `finish_work_order` or `deliver` once the target is achieved.

This skill ensures robustness by prioritizing dependency verification and sequential processing, avoiding errors from missing prerequisites while minimizing unnecessary steps.