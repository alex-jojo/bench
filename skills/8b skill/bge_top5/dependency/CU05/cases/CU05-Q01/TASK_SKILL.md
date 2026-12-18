<trajectory_skill id="CU05-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules**:  
1. **Dependency Chain**: To achieve `export_ready`, prerequisite components must be installed in the order: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`. This sequence ensures all dependencies are met for the final component.  
2. **Resource Management**: Each installation consumes one work unit, and remaining calls decrease accordingly. Installation must be prioritized to avoid exhausting work units before completing the chain.  
3. **Submission Condition**: Only submit when `export_ready` is available, as the required output is explicitly `export_ready`.  

**Observations**:  
- The trajectory confirms that installing components sequentially (as above) leads to a successful submission with `export_ready` as the final output.  
- Each step added a new component to `available_outputs`, incrementing the process score, indicating incremental progress toward the goal.  

**Unresolved Cases**:  
- **Alternative Order**: The evidence does not rule out the possibility of a different installation order achieving `export_ready` (e.g., skipping some components). However, the observed success with this sequence supports its validity.  
- **Prerequisite Validation**: The trajectory assumes dependencies exist between components (e.g., `layout` requires `text`), but the rules do not explicitly define these relationships, leaving room for alternative interpretations.  

**Caveats**:  
- A single successful trajectory cannot confirm this sequence is the only valid path. Other sequences might also work if dependencies are satisfied.  
- The requirement to install only "missing components" for `export_ready` is interpreted as necessitating all intermediate components in this case, but this may vary based on hidden rules.
</trajectory_skill>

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

<trajectory_skill id="CU05-R14">


### Skill: Print Installation Dependency Management  
**Supported Rules:**  
1. **Prerequisite Validation:** Installing `print_ready` requires all its dependencies (e.g., `layout_ready`, `text_ready`, `font_ready`) to be installed first. Missing prerequisites void the installation and end the order.  
2. **Component-Specific Dependencies:** The `install_export` failure in this case indicates that dependencies for `export_ready` (e.g., `layout_ready` or `raster_ready`) were unmet, but this does not directly affect `print_ready`. However, `print_ready` may have unobserved dependencies (e.g., `screen_ready` or `preview_ready`) that were not tested here.  
3. **Independent Installations:** Components like `text_ready` or `font_ready` can be installed independently if their prerequisites are met, but their installation does not inherently enable `print_ready` without additional steps.  

**Observations:**  
- The trajectory installed `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` but skipped `print_ready` and `layout_ready`.  
- The failed `install_export` step highlights that missing prerequisites (e.g., `layout_ready`) can irreversibly void the candidate, but this does not confirm or deny dependencies for `print_ready`.  
- The final submission was never attempted, as the required `print_ready` was not installed.  

**Unresolved Cases:**  
- The exact dependencies for `print_ready` are not explicitly defined in the evidence.  
- It is unclear whether `layout_ready` or other components (e.g., `screen_ready`) are prerequisites for `print_ready`.  

**Untested Possibility:**  
- `print_ready` might require `layout_ready` or `screen_ready`, which were not installed in this trajectory.  

**Evidence Rules Out:**  
- The failure of `install_export` does not imply `print_ready` is unachievable; it only indicates that `export_ready` had unmet prerequisites.  
- Installing `text_ready` or `font_ready` alone does not fulfill the `print_ready` requirement.  

**Action Guidance:**  
Always verify component dependencies before installation. For `print_ready`, ensure all prerequisites (e.g., `layout_ready`, `text_ready`, `screen_ready`) are installed and validated. Submit only when `print_ready` and all required outputs are confirmed.
</trajectory_skill>