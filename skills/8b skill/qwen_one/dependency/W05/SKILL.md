

### Reusable Skill: Sequential Processing with Inspection and Submission

**Supported Rules:**
1. **Dependency Order:** Process steps in the order of dependencies. For example, `treat_core` must precede `form_core`, which precedes `shape_joint`, and so on. This ensures prerequisites are met before initiating subsequent steps.
2. **Inspection After Each Step:** After performing a processing operation, inspect the workpiece to confirm the output is available. This validates intermediate results and prevents errors from missing prerequisites.
3. **Submission Condition:** Use `finish_work_order` for local targets (e.g., `output:form_core`) or `deliver` for delivery orders (e.g., `delivered`) only when all required outputs are confirmed via inspection.
4. **Prerequisite Check:** If a step fails due to missing prerequisites (e.g., `missing_processing_prerequisite`), skip the step and proceed to the next required operation. This avoids invalid operations that scrap the workpiece.

**Applicability:**
- **Single-Step Tasks:** Directly apply the processing step (e.g., `treat_core` for `output:treat_core`) followed by inspection and submission.
- **Multi-Step Tasks:** Follow the dependency chain (e.g., `treat_core` → `form_core` → `assemble_unit` → `deliver`) with inspections after each step.
- **Preexisting Inputs:** If starting stock includes required inputs (e.g., `activated_joint`), skip redundant steps and proceed to dependent operations.

**Unresolved Cases:**
- **Ambiguous Dependencies:** Some workflows (e.g., `tune_unit` in R16) require additional steps not strictly tied to prior outputs. Further observation is needed to determine if these are optional or mandatory.
- **Submission Tool Choice:** Distinguishing between `finish_work_order` and `deliver` requires explicit rules based on target types (local vs. product delivery), which are not fully resolved in the data.

**Example Workflow:**
1. **Inspect** starting stock to identify available outputs.  
2. **Process** required steps in dependency order (e.g., `treat_core`, `form_core`, `shape_joint`).  
3. **Inspect** after each step to confirm outputs.  
4. **Submit** using `finish_work_order` or `deliver` once all target outputs are achieved.  

This skill balances efficiency (minimizing calls) with correctness (ensuring prerequisites are met), avoiding scrap risks from invalid operations.