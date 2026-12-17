

### Reusable Skill: Sequential Processing with Prerequisite Checks

**Supported Rules:**
1. **Prerequisite-Driven Execution:**  
   - If a required output is missing, execute the processing step that generates it.  
   - Example: If `output:treat_core` is absent, run `treat_core` first. If present, skip to subsequent steps.  
   - *Applicability:* All work orders with missing outputs (e.g., R01, R05).  
   - *Counterexample:* R11 fails because `form_core` is attempted without `treat_core` (missing prerequisite).  

2. **Sequential Dependency Chain:**  
   - Process steps in the order dictated by their dependencies.  
   - Example: `treat_core` → `form_core` → `assemble_unit` (R05).  
   - *Applicability:* Multi-step workflows requiring cumulative outputs (e.g., R05, R08).  
   - *Counterexample:* R12 fails due to incorrect order (`shape_joint` without `form_core`).  

3. **Inspection First:**  
   - Begin with `inspect` to identify available outputs and avoid redundant steps.  
   - *Applicability:* All trajectories (e.g., R01, R06).  
   - *Counterexample:* R13 fails by skipping inspection, leading to missing prerequisites.  

4. **Submission Only When Complete:**  
   - Submit via `finish_work_order` or `deliver` only after all required outputs are achieved.  
   - *Applicability:* Final steps in successful workflows (e.g., R01, R08).  
   - *Counterexample:* R18 fails due to premature submission (`publication_rejected`).  

**Unresolved Cases:**  
- **Parallelizable Steps:** Some steps (e.g., `calibrate_bench`, `tune_unit`) may not depend on others, but their order is not explicitly defined (e.g., R06, R10).  
- **Ambiguous Prerequisites:** Work orders with overlapping dependencies (e.g., R17) may require additional rules to resolve step prioritization.  
- **Redundant Outputs:** Cases where multiple steps produce the same output (e.g., R20) risk reprocessing, necessitating explicit checks for existing stock.  

**Skill Summary:**  
This skill ensures efficient processing by prioritizing prerequisite checks, sequential dependencies, and inspection. It avoids redundant steps and premature submission, but unresolved cases involving parallelizable tasks or ambiguous dependencies require further refinement.