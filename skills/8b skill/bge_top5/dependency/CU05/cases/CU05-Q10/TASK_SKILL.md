<trajectory_skill id="CU05-R02">


### Provisional Skill: Export Installation Dependency Verification  
**Supported Rules:**  
1. **Prerequisite Check:** Installing `export_ready` requires prior installation of components not explicitly listed in the starting stock (e.g., `layout_ready`, `text_ready`, or `pdf_ready`).  
2. **Order Sensitivity:** The sequence of installation affects success; installing `export_ready` prematurely (before dependent components) voids the image.  
3. **Resource Constraints:** Installing `export_ready` consumes a work unit and reduces remaining calls, necessitating careful resource management.  

**Applicability:**  
- Valid for work orders requiring `export_ready` as a target output.  
- Applicable when starting_stock does not include `export_ready` or its dependencies.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `export_ready` depend on components not listed in the tools (e.g., external libraries or custom modules)?  
- **Evidence Rules Out:** Installing `export_ready` without `layout_ready` or `text_ready` (common dependencies in similar tasks) directly causes failure.  

**Preserved Alternatives:**  
- The failure might stem from unobserved prerequisites (e.g., `raster_ready` or `preview_ready`).  
- The order of installing `font_ready`/`glyph_ready` could interact with `export_ready` in ways not yet documented.  

**Observations:**  
- `install_export` failed due to a missing prerequisite, not resource exhaustion.  
- `glyph_ready` and `font_ready` were installed successfully but insufficient for `export_ready`.  
- The voided candidate indicates irreversible failure, ending the work order.  

**Actionable Insight:**  
Always inspect available_outputs and infer dependencies (e.g., via `layout_ready` or `text_ready`) before installing `export_ready` to avoid voiding the image.
</trajectory_skill>

<trajectory_skill id="CU05-R06">


### Skill: Prerequisite Validation for Component Installation  
**Supported Rules**:  
- **Install only missing components** required for the target output (`glyph_ready`).  
- **Prerequisites must be met** before installing a component (e.g., `preview_ready` failed due to missing dependencies).  
- **Independent installations** (e.g., `font_ready`, `text_ready`) may be performed but are not mandatory for the task.  

**Observations**:  
- The trajectory installed `glyph_ready` (target output) successfully but failed when attempting to install `preview_ready` due to a **missing prerequisite** (evidence: `process_score` 0.5, `candidate_void` status).  
- `preview_ready` was not required for the task, so its installation was unnecessary and led to a voided candidate.  

**Unresolved Cases**:  
- The exact prerequisite for `preview_ready` is unspecified (could depend on components like `layout_ready` or `raster_ready`).  
- Installing non-target components (e.g., `font_ready`, `text_ready`) may or may not be required in other workflows.  

**Untested Possibility**:  
- A different sequence of installations might avoid voiding the candidate (e.g., installing `layout_ready` before `preview_ready`).  

**Evidence Rules Out**:  
- Installing `preview_ready` without its prerequisites permanently voids the image (confirmed by `candidate_voided: true`).  
- The task success hinges on completing only the required output (`glyph_ready`), not additional components.  

**Recommendation**:  
Prioritize installing only the target output and explicitly verify prerequisites for optional components to avoid voiding the image.
</trajectory_skill>

<trajectory_skill id="CU05-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
1. **Dependency Chain:** To achieve `preview_ready`, components must be installed in the order: `runtime`, `glyph`, `font`, `text`, `raster`, `screen`, then `preview`. This sequence ensures all prerequisites for `preview_ready` are met.  
2. **Prerequisite Validation:** Each installation step adds a new output to `available_outputs`, confirming that missing components are installed incrementally.  
3. **Submission Condition:** Once `preview_ready` is installed, submission is valid if all required outputs (including indirectly dependent components) are present.  

**Observations Establish:**  
- The trajectory successfully achieved `preview_ready` by installing six prerequisite components before the final step.  
- The process score increased linearly with each installation, suggesting each step contributed to the final outcome.  
- No irreversible failures occurred, validating the sequence as a viable path.  

**Untested Possibility vs. Ruled Out Cases:**  
- **Untested:** Alternative installation orders (e.g., skipping `raster` or `screen`) might still satisfy dependencies, but this case does not confirm or deny this.  
- **Ruled Out:** Installing `preview` before its prerequisites (e.g., `screen`, `text`) would void the image, as observed in the common instructions.  

**Alternative Explanations Preserved:**  
- The required output `preview_ready` may depend on implicit dependencies not explicitly listed in the task, necessitating the installation of unrelated components.  
- The sequence could be a coincidence, but the consistent success of this path in the provided evidence supports its validity.  

**Applicability:** This skill applies to work orders requiring `preview_ready` where dependencies are not explicitly defined, but incremental installation of components is feasible.
</trajectory_skill>

<trajectory_skill id="CU05-R12">


### Skill: Preview Installation Dependency  
**Supported Rule:** Installing `preview_ready` requires `layout_ready` to be present as a prerequisite.  
**Applicability:** This rule applies when the target output is `preview_ready` and the available outputs include `runtime_ready` (as in the starting stock).  
**Observations:**  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite` error, indicating a dependency was unmet.  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready`, but `layout_ready` was not installed.  
- The failure rules out the possibility that the missing prerequisite was a component already installed (e.g., `text_ready` or `runtime_ready`).  

**Unresolved Cases:**  
- The exact dependency for `preview_ready` is untested. While `layout_ready` is a plausible candidate, other components (e.g., `export_ready`, `raster_ready`) could also be required.  
- The error could stem from an unlisted prerequisite (e.g., a resource or configuration step).  

**Action Guidance:**  
- Verify `layout_ready` is installed before attempting `install_preview`.  
- If `layout_ready` is present and the error persists, investigate additional dependencies or resequence installations.
</trajectory_skill>

<trajectory_skill id="CU05-R16">


### Skill: Component Installation Order and Prerequisite Validation  
**Supported Rules:**  
1. **Sequential Installation Validity:** Installing components in the order `glyph`, `font`, `text`, `layout`, `raster` is valid and does not inherently void the image, as evidenced by the successful creation of `raster_ready` without prerequisite failures.  
2. **Prerequisite Sensitivity:** Attempting to install `preview` after `raster` fails due to a missing prerequisite, indicating dependencies not explicitly listed in the tool descriptions (e.g., potential reliance on `layout` or `text` components).  
3. **Task-Specific Scope:** The failure to complete the task (due to `preview`'s prerequisite) does not invalidate prior steps, as the target output `raster_ready` was achieved.  

**Applicability:**  
- Use sequential installation for components with no explicit dependencies (e.g., `glyph`, `font`, `text`, `layout`, `raster`).  
- Validate prerequisites for optional components (e.g., `preview`) before installation, as missing dependencies may cause irreversible failures.  

**Unresolved Cases:**  
- The exact prerequisite for `preview` remains unspecified, as the failure occurred without explicit error details.  
- The absence of `preview` in the required output does not confirm whether its prerequisites are irrelevant to the task or if they are implicitly tied to other components.  

**Observations:**  
- The trajectory demonstrates that installing `raster` is independent of prior steps (except `runtime_ready` from starting stock).  
- The failure of `preview` highlights the risk of untested dependencies, which cannot be inferred from the provided tool descriptions.  

**Caveats:**  
- This example does not establish a universal rule about `preview`'s prerequisites; it only identifies a failure in this specific context.  
- Independent installations (e.g., `font`, `text`) may be reordered without affecting the validity of the task scope.
</trajectory_skill>