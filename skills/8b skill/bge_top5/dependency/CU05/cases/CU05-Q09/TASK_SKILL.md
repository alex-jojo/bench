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

<trajectory_skill id="CU05-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rule**: To achieve `pdf_ready`, install components in the order: `runtime`, `glyph`, `font`, `text`, `layout`, then `pdf`. This sequence ensures all prerequisites are met without voiding the image.  
**Applicability**: Valid for work orders requiring `pdf_ready` where starting_stock is empty and components are supplier-locked.  
**Unresolved Cases**:  
- **Alternative Order**: The trajectory does not rule out installing `layout` before `text` or other permutations.  
- **Dependency Scope**: No explicit dependency links exist between components (e.g., `layout` may or may not require `text`).  
- **Work Unit Impact**: Installing components sequentially consumes work units (11 → 5 in this case), but the exact cost varies with tool selection.  
**Evidence**: The successful trajectory installs components in this order without voiding the image, but a single example cannot confirm this is the only valid sequence.
</trajectory_skill>

<trajectory_skill id="CU05-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness

**Supported Rules:**  
1. **Install Required Component Last:** The Print component (`print_ready`) must be installed after other components (e.g., `runtime_ready`, `font_ready`, etc.) to ensure compatibility and workflow completion.  
2. **Independent Installations May Be Reordered:** While the example installs components sequentially, the rules allow reordering independent installations. However, the observed trajectory suggests a specific order may be effective.  
3. **Submit When All Required Outputs Are Ready:** Once `print_ready` is installed, submission is valid if all prerequisites (e.g., `text_ready`, `raster_ready`) are present.  

**Observations:**  
- The trajectory successfully installs `print_ready` as the final step, preceded by `runtime`, `glyph`, `font`, `text`, `raster`, and `print` components.  
- Each installation step added a new output to `available_outputs`, confirming no prerequisites were missed.  
- The submission was accepted, validating the sequence.  

**Unresolved Cases:**  
- **Dependency Uncertainty:** The example assumes no explicit dependencies between components, but the order might have been arbitrary. Future tasks could test if omitting intermediate steps (e.g., skipping `text_ready`) affects success.  
- **Alternative Orders:** While the observed order worked, other sequences (e.g., installing `print_ready` first) may also succeed, as independent installations are allowed.  

**Caveats:**  
- This skill applies to tasks requiring `print_ready` as the final output.  
- A single successful trajectory does not confirm all possible sequences are valid.  
- Resource constraints (e.g., work units) must be tracked to avoid premature termination.  

This skill emphasizes the observed pattern of sequential installation for `print_ready` while preserving flexibility for alternative orders.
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