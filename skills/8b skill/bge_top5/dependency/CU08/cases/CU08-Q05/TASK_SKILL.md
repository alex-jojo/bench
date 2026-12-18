<trajectory_skill id="CU08-R06">


### Provisional Skill: Dependency Verification for Print Installation  
**Supported Rules:**  
- **Prerequisite Check:** Installing the Print component requires unobserved prerequisites not fulfilled in this trajectory (e.g., Layout, Export, or other components).  
- **Order Sensitivity:** Components like Print may depend on prior installations (e.g., Layout or Export) not explicitly listed in the available outputs.  
- **Irreversible Failure:** Attempting to install Print without its prerequisites voids the image and ends the order, as observed in this case.  

**Applicability:**  
This rule applies when installing Print or similar components with unverified dependencies. The evidence rules out installing Print without its prerequisites, but does not confirm the exact dependencies (e.g., Layout or Export).  

**Unresolved Cases:**  
- The specific prerequisite(s) for Print are not identified in this trajectory.  
- Alternative explanations (e.g., missing components like Layout or Export) remain possible.  

**Observations:**  
- Steps 1–4 successfully installed Glyph, Font, Text, and Screen without prerequisites.  
- Step 5 failed due to a missing prerequisite, indicating Print’s dependencies were unmet.  
- The starting stock included only `runtime_ready`, and no other components were installed before Print.  

**Note:** This case does not establish a general "always" or "never" rule for Print installation but highlights the necessity of verifying dependencies before installation.
</trajectory_skill>

<trajectory_skill id="CU08-R10">


### Provisional Skill: PDF Installation Prerequisites  
**Supported Rules:**  
- **Installation Dependency:** Installing `pdf_ready` requires prerequisite components to be installed first.  
- **Failure Condition:** Attempting to install `pdf_ready` without meeting prerequisites voids the candidate image and ends the order.  
- **Resource Management:** Each installation attempt consumes a work unit, and incomplete operations (e.g., missing prerequisites) prevent progress.  

**Observations Established:**  
- In the recorded case, `install_pdf` failed with a `missing_processing_prerequisite` error after installing `font_ready` and `glyph_ready`, but not `layout_ready` or other potential dependencies.  
- The starting stock included `runtime_ready`, which was already present, but this was insufficient for `pdf_ready`.  
- The sequence of steps (installing `glyph`, `font`, then `pdf`) highlights that dependencies beyond the installed components (e.g., `layout`, `text`, or `preview`) may be required.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisites for `pdf_ready` (e.g., `layout_ready`, `text_ready`, or `raster_ready`) are not confirmed.  
- **Evidence Rules Out:** `pdf_ready` cannot be installed without at least one prerequisite component, as demonstrated by the failure in this instance.  

**Alternative Explanations:**  
- The failure could stem from missing components like `layout_ready` or `text_ready`, which are not explicitly listed in the trajectory.  
- The order of installation (e.g., installing `layout` before `pdf`) might be critical, but this was not tested in the recorded case.  

**Applicability:**  
This skill applies to workflows requiring `pdf_ready` as a target output. It emphasizes verifying prerequisite components (e.g., `layout`, `text`, or `raster`) before attempting `pdf_ready` installation.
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