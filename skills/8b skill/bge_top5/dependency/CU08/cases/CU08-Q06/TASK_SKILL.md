<trajectory_skill id="CU08-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  

**Supported Rules:**  
1. **Dependency Chain:** To achieve `export_ready`, a sequence of components must be installed in the order: `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, and finally `export`. This order ensures all prerequisites for `export_ready` are met, even if the target output explicitly names only `export_ready`.  
2. **Submission Condition:** Submission requires all outputs (including those not explicitly named in `required_output`) to be ready. The `submit_installation` tool is triggered only when every output listed in `available_outputs` is complete.  

**Observations Establish:**  
- The trajectory demonstrates that installing `export_ready` depends on intermediate components (e.g., `layout`, `pdf`, `raster`) being installed first.  
- Each installation step incrementally adds outputs to `available_outputs`, with `export_ready` being the final component installed before submission.  
- The process score increases linearly with each step, suggesting that each installation contributes to the overall success, even if indirectly.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., installing `pdf` before `layout`) might also work, but this example does not confirm or rule out such sequences.  
- The necessity of all intermediate components for `export_ready` is inferred from the trajectory but not explicitly stated in the rules.  

**Evidence Rules Out:**  
- Installing `export_ready` without prior components (e.g., skipping `layout` or `pdf`) would void the image, as the trajectory shows no such attempt.  
- Submitting before all outputs are ready (e.g., omitting `raster`) would fail, as the final step explicitly waits for all components.  

**Alternative Explanations:**  
- The sequence might reflect a hidden dependency graph (e.g., `export` requiring `pdf` for rendering).  
- The order could be arbitrary, with the trajectory coincidentally aligning with a valid path.  

This skill applies to workflows where `export_ready` is the target, but intermediate components are prerequisites. It does not generalize to cases where dependencies differ.
</trajectory_skill>

<trajectory_skill id="CU08-R02">


### Provisional Skill: Export Installation Dependency

**Supported Rules:**  
- **Install Export** requires all prerequisites to be fulfilled before attempting installation.  
- **Prerequisites for Export** may include components like `layout_ready`, `pdf_ready`, or others not explicitly listed in the trajectory (e.g., `raster_ready`, `screen_ready`).  
- **Independent Installations** (e.g., `font_ready`, `text_ready`) do not satisfy Export's dependencies.  

**Applicability:**  
This rule applies when the target output is `export_ready`, and the available outputs do not include the required dependencies for Export. The trajectory demonstrates that installing `font` and `text` alone is insufficient.  

**Unresolved Cases:**  
- The exact prerequisites for `export_ready` are not explicitly stated in the evidence.  
- The failure could stem from missing components like `layout_ready` or `pdf_ready`, which are not tested here.  

**Observations:**  
- The installation of `export_ready` failed due to a `missing_processing_prerequisite` after installing `font` and `text`.  
- The system rules out that `font_ready` and `text_ready` alone are sufficient for Export.  

**Alternative Explanations:**  
- The Export component might depend on a hidden or unlisted prerequisite (e.g., `runtime_ready` was already present, but `layout_ready` was missing).  
- The failure could also result from a missing resource (e.g., work units) during the final installation step.  

**Action Guidance:**  
Before installing `export_ready`, verify the presence of all required dependencies (e.g., `layout_ready`, `pdf_ready`) and ensure sufficient work units are available. Use `inspect` to confirm available outputs and prerequisites.
</trajectory_skill>

<trajectory_skill id="CU08-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
- **Dependency Chain:** Installing components in the order `runtime → glyph → font → text → screen → preview` sequentially unlocks required outputs, culminating in `preview_ready`. Each step increases available_outputs, enabling subsequent installations.  
- **Resource Management:** Each installation consumes 1 work unit, reducing remaining calls and work_units. The trajectory demonstrates that 5 work units were used (initial 11 → final 5).  
- **Submission Condition:** `submit_installation` is valid only when `preview_ready` is in `available_outputs` (confirmed in step 7).  

**Observations Establish:**  
- The observed sequence of installations does not explicitly require dependencies between components (e.g., `runtime` is installed first, but no prerequisite is enforced in the rules).  
- The final submission succeeds when `preview_ready` is present, confirming it meets the target `required_output`.  

**Unresolved Cases:**  
- **Alternative Orders:** The rules allow reordering independent installations, but this trajectory only tests one sequence. Other orders (e.g., installing `preview` before `runtime`) remain untested.  
- **Prerequisite Ambiguity:** While no explicit dependencies are stated, the observed sequence might implicitly assume component readiness (e.g., `runtime` enabling later steps). This is not ruled out but also not confirmed.  

**Caveats:**  
- A single successful trajectory does not validate or invalidate other installation orders.  
- The absence of failed attempts in the evidence prevents conclusions about invalid sequences.  

**Preserved Alternatives:**  
- The workflow could succeed with reordered installations (e.g., `preview` first, if allowed by rules).  
- The observed sequence may or may not reflect implicit dependencies not explicitly stated in the rules.
</trajectory_skill>

<trajectory_skill id="CU08-R12">


### Provisional Skill: Preview Installation Prerequisites  
**Supported Rules:**  
- **Dependency Check:** Installing `preview_ready` requires prerequisite components not explicitly listed in the trajectory (e.g., `layout_ready`, `export_ready`, or others).  
- **Prerequisite Failure:** The trajectory demonstrates that installing `preview_ready` failed due to a missing prerequisite, invalidating the candidate image.  
- **Independent Installations:** Components like `font_ready`, `glyph_ready`, and `text_ready` can be installed independently but do not suffice for `preview_ready`.  

**Observations:**  
- The sequence installed `glyph`, `font`, `text`, and `runtime` (starting stock), but `preview` failed at step 4 with a `missing_processing_prerequisite` error.  
- The available outputs before failure included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, none of which are explicitly tied to `preview` in the tool descriptions.  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` is untested (e.g., `layout_ready`, `raster_ready`, or a combination).  
- The failure does not rule out the possibility that `preview_ready` could succeed with other prerequisites, but this instance lacks evidence.  

**Alternative Explanations:**  
- The prerequisite might be a hidden dependency (e.g., `layout_ready` or `pdf_ready`).  
- The failure could stem from resource exhaustion (e.g., work units) rather than missing components, though the trajectory shows sufficient units (11 → 7).  

**Applicability:**  
This skill applies to workflows requiring `preview_ready`, emphasizing the need to verify prerequisites before installation. The example does not establish an "always" or "never" rule but highlights the necessity of checking dependencies.
</trajectory_skill>

<trajectory_skill id="CU08-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness

**Supported Rule**:  
To achieve `print_ready`, install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, and `print`. This order ensures all prerequisites are met before finalizing the `print_ready` output.  

**Observations**:  
- The trajectory demonstrates that installing these components sequentially (without skipping steps) leads to a successful submission (`process_score: 1.0`).  
- Each installation step adds a new output to `available_outputs`, confirming no missing prerequisites during the process.  
- The `print_ready` component is installed last, aligning with the required output.  

**Untested Possibility**:  
Alternative installation orders (e.g., omitting `raster` or rearranging `text`/`layout`) might still achieve `print_ready`, but this case does not validate or rule out such paths due to the single-example constraint.  

**Evidence Rules Out**:  
- Installing `print` without prior components (e.g., skipping `runtime` or `text`) would fail, as the trajectory shows `print_ready` depends on earlier installations.  
- Reusing uninstalled components or attempting to install a component already in `available_outputs` would void the image, as per the rules.  

**Preserved Alternatives**:  
- Other component sequences might work if dependencies are met, but this trajectory only confirms the specific order above.  
- The `submit_installation` step is valid only when all required outputs (including `print_ready`) are present.  

This skill applies to work orders requiring `print_ready` with no pre-existing components, but independent installations may reorder steps if dependencies are satisfied.
</trajectory_skill>