

### Reusable Skill: Sequential Processing with Inspection and Submission

**Supported Rules:**  
1. **Inspection First:** Begin by inspecting available outputs and completed operations to determine prerequisites.  
2. **Prerequisite-Driven Processing:** Execute processing steps only if their inputs are available (either from starting stock or prior steps).  
3. **Order of Operations:** Process in a sequence that satisfies dependencies (e.g., `treat_core` → `form_core` → `assemble_unit`).  
4. **Submission:** Use `finish_work_order` for local targets or `deliver` for delivery orders once all required outputs are achieved.  

**Applicability:**  
- **Local Orders:** Directly produce the required output (e.g., `treat_core`, `form_core`) via single-step processing.  
- **Product Orders:** Chain multiple steps (e.g., `shape_joint` → `assemble_unit` → `package_unit`) to meet acceptance rules.  
- **Precondition Handling:** Skip steps if inputs are already present in starting stock (e.g., `activate_joint` preloaded).  

**Unresolved Cases:**  
- **Ambiguous Dependencies:** Some workflows (e.g., `tune_unit`) require intermediate steps not strictly defined by prerequisites (e.g., `calibrate_bench`).  
- **Optimal Call Efficiency:** Variations in step order (e.g., `form_core` vs. `shape_joint` first) may affect call count but not success.  

**Example Workflow:**  
1. Inspect → 2. Process missing prerequisites (e.g., `treat_core`) → 3. Inspect again → 4. Process next step (e.g., `form_core`) → 5. Repeat until target output is achieved → 6. Submit via `finish_work_order` or `deliver`.  

**Key Insight:**  
The skill prioritizes dynamic dependency resolution via inspection, ensuring minimal redundant steps while adhering to fixed acceptance rules.