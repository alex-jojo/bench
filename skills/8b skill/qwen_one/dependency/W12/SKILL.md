

### Reusable Skill: Sequential Processing with Prerequisite Checks

**Supported Rules and Applicability:**
1. **Prerequisite-Driven Processing:**  
   - If the target output requires a sequence (e.g., `form_core` depends on `treat_core`), perform steps in order of dependencies.  
   - Example: `treat_core` → `form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.  
   - **Unresolved Case:** If multiple prerequisites exist (e.g., `form_core` and `shape_joint`), prioritize based on observed success in trajectories (e.g., `form_core` precedes `assemble_unit`, which precedes `tune_unit`).

2. **Leverage Starting Stock:**  
   - Skip steps if required inputs are already present.  
   - Example: If `treat_core` is in starting stock, skip `treat_core` and proceed to `form_core`.  
   - **Unresolved Case:** Ambiguity in whether `treat_core` is a prerequisite for `form_core` (observed in R02 and R05). Assume it is optional unless explicitly required by the target.

3. **Inspection as a Diagnostic Tool:**  
   - Use `inspect` to verify available outputs and determine missing prerequisites.  
   - Example: In R01, `inspect` confirmed `treat_core` was available, enabling direct submission.  
   - **Unresolved Case:** If `inspect` reveals conflicting prerequisites (e.g., `form_core` and `shape_joint` both required), resolve by following the sequence observed in successful trajectories (e.g., `form_core` before `assemble_unit`).

4. **Submission Strategy:**  
   - Use `finish_work_order` for local targets (e.g., `output:form_core`) or `deliver` for delivery orders.  
   - **Unresolved Case:** If the target is ambiguous (e.g., `product-orion`), ensure all required outputs (e.g., `assemble_unit`, `calibrate_bench`, `tune_unit`) are completed before submission.

**Key Observations:**  
- **Success Patterns:** Trajectories with minimal steps (e.g., R01–R04) succeeded by directly using starting stock or single-step processing. Complex targets (e.g., R05, R07) required sequential processing with explicit prerequisite checks.  
- **Failure Patterns:** Failed trajectories (e.g., R11–R20) occurred due to missing prerequisites (e.g., `form_core` without `treat_core`) or incorrect submission (e.g., submitting before all required outputs were completed).  

**Unresolved Alternatives:**  
- **Prerequisite Conflicts:** Cases where multiple steps could be performed in parallel (e.g., `shape_joint` and `calibrate_bench`) require further observation to determine optimal order.  
- **Ambiguous Targets:** For product delivery (`delivered`), ensure all assembly and calibration steps are completed before packaging and submission.  

**Skill Summary:**  
This skill prioritizes prerequisite checks, leverages starting stock, and uses inspection to dynamically adapt processing steps. It ensures minimal calls by skipping redundant steps and adhering to observed success patterns, while resolving ambiguities through sequential dependency resolution.