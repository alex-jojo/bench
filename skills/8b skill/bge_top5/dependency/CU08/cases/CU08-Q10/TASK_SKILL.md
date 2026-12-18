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

<trajectory_skill id="CU08-R16">


### Provisional Skill: Targeted Component Installation for Required Output

**Supported Rules:**  
1. **Install Only Required Components:** Focus exclusively on installing components necessary for the `required_output` (e.g., `raster_ready`). Avoid installing unrelated components (e.g., `pdf_ready`) that are not explicitly needed for the task.  
2. **Dependency Order Matters:** Install components in an order that ensures prerequisites for the target output are met before attempting to install it. For example, if `raster_ready` depends on `layout_ready` or `text_ready`, these should be installed first.  
3. **Avoid Unnecessary Actions:** Installing non-essential components (e.g., `pdf_ready`, `screen_ready`) may introduce dependencies or void the image if prerequisites are unmet, leading to task failure.  

**Observations:**  
- The trajectory failed due to an irreversible failure during `install_pdf`, which was not required for the target `raster_ready`. This rules out the possibility that `pdf_ready` is a prerequisite for `raster_ready` in this context.  
- The available outputs after steps 1–5 included `font_ready`, `glyph_ready`, `layout_ready`, `screen_ready`, and `text_ready`, but `raster_ready` was never installed. This confirms the task failure was due to omitting the required component.  

**Unresolved Cases:**  
- **Alternative Dependency Paths:** It is possible that `raster_ready` depends on components not installed (e.g., `print_ready`, `preview_ready`), but the evidence does not confirm this.  
- **Prerequisite Conflicts:** The failure during `install_pdf` suggests that installing unrelated components may trigger hidden prerequisites, but this is untestable without further data.  

**Applicability:**  
This skill applies to work orders where the target output is explicitly defined (e.g., `raster_ready`). It assumes that only components directly contributing to the required output should be installed, and that unnecessary installations risk voiding the image.
</trajectory_skill>

<trajectory_skill id="CU08-R19">


### Provisional Skill: Sequential Component Installation for Text Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install `runtime_ready`, `glyph_ready`, `font_ready` before `text_ready` to satisfy prerequisites for the required output (`text_ready`).  
2. **Single-Use Installation**: Each component must be installed exactly once; reinstallation or installation of already-ready components voids the image.  
3. **Resource Management**: Use remaining work units efficiently (e.g., 11 units initially, 7 left after submission).  

**Applicability**:  
- Valid for work orders requiring `text_ready` where dependencies (e.g., `runtime`, `font`, `glyph`) are missing and no explicit dependency rules are defined.  
- Assumes components are installed in the observed sequence to avoid voiding the image.  

**Unresolved Cases**:  
- **Alternative Orders**: Other installation sequences (e.g., `font` before `glyph`) may also work if dependencies are satisfied, but this is untested.  
- **Implicit Dependencies**: The trajectory assumes `text_ready` depends on `font`, `glyph`, and `runtime`, but this is inferred from the success of the observed sequence, not explicitly stated in the context.  

**Evidence Rules Out**:  
- Installing `text_ready` without prior `font`, `glyph`, or `runtime` would void the image (as seen in the trajectory's irreversible failure prevention).  
- Submitting before all required outputs are ready (e.g., missing `text_ready`) would fail, as the trajectory successfully submitted only after `text_ready` was installed.  

**Preserved Alternatives**:  
- The observed sequence is one valid path, but other dependency-respecting orders (e.g., `font` → `glyph` → `runtime`) may also work if prerequisites are met.  
- The role of `runtime` as a foundational component is implied but not explicitly confirmed by the data.
</trajectory_skill>