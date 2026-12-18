<trajectory_skill id="CU11-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules**:  
1. **Component Dependencies**: Install components in the order `runtime → glyph → font → layout → pdf → export` to ensure prerequisite satisfaction and avoid voiding the image. Each step adds a new output to `available_outputs`, reducing work units by 1 per installation.  
2. **Submission Condition**: Submit only after `export_ready` is installed, as confirmed by the terminal observation of `publication_accepted`.  
3. **Resource Management**: Use work units efficiently (1 per installation), ensuring no overuse (initial 11 units → final 5 units remaining).  

**Applicability**:  
- Valid for work orders requiring `export_ready` as the sole output, with no pre-existing components in `starting_stock`.  
- Assumes components are supplier-locked and installation order does not violate legal constraints (e.g., reordering independent installations).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out other installation sequences (e.g., installing `layout` before `font`) if dependencies exist. The observed order may reflect a heuristic rather than a strict dependency chain.  
- **Irreversible Failures**: No failed steps were recorded, so the skill cannot generalize to scenarios with missing prerequisites or resource exhaustion.  
- **Generalization**: This trajectory does not establish an "always" rule for component order; success depends on the specific component interdependencies and starting conditions.  

**Observations**:  
- Each installation step incrementally built `available_outputs` without voiding the image.  
- The final submission succeeded only after `export_ready` was installed, confirming it as the required_output.  
- No invalid actions or irreversible failures occurred, preserving the image until submission.  

**Untested Possibilities**:  
- Installing `export` earlier without prior components might void the image (not tested here).  
- Reordering non-sequential installations (e.g., `pdf` before `layout`) could yield different outcomes.  

**Conclusion**: The observed sequence works for this case, but alternative paths remain possible. The skill emphasizes the observed workflow while acknowledging limitations in generalization.
</trajectory_skill>

<trajectory_skill id="CU11-R09">


### Provisional Skill: PDF Installation Dependency Sequence  
**Supported Rules:**  
- **Prerequisite Order:** The successful installation of `pdf_ready` in this case required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready`. This sequence aligns with the observed trajectory where these components were installed before `pdf_ready`.  
- **Independent Reordering:** The common instructions allow independent installations to be reordered, but this example demonstrates a valid sequence. Other sequences may also work if dependencies are met, though this is untested.  
- **Single-Use Constraint:** Installing a component that is already available voids the image, so each component must be installed exactly once.  

**Observations:**  
- The trajectory shows that `pdf_ready` was installed after four other components, suggesting they may be prerequisites. However, the problem does not explicitly define dependencies, so this is inferred from the sequence.  
- The submission succeeded only after all required outputs (including `pdf_ready`) were available, confirming that the final step was valid.  

**Unresolved Cases:**  
- **Alternative Dependencies:** It is possible that `pdf_ready` does not strictly require the prior components, and the observed sequence was coincidental. This remains untested.  
- **Resource Constraints:** The work units and calls were sufficient in this case, but the skill does not address scenarios with limited resources.  

**Applicability:**  
This rule applies to work orders requiring `pdf_ready` where the components `runtime`, `glyph`, `font`, and `layout` are prerequisites. However, it does not establish a universal dependency rule.
</trajectory_skill>

<trajectory_skill id="CU11-R11">


### Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
1. **Dependency Chain:** Install components in the order `Runtime → Glyph → Font → Layout → PDF → Screen → Preview` to ensure all prerequisites for `preview_ready` are met. Each step adds a component that enables subsequent installations or directly contributes to the final output.  
2. **Resource Management:** Each installation consumes one work unit, requiring careful tracking to avoid depletion before submission.  
3. **Submission Timing:** Submit only after all required outputs (including `preview_ready`) are installed and verified.  

**Observations:**  
- The trajectory successfully installs components incrementally, with each step increasing `available_outputs` and reducing work units.  
- The final submission was accepted after `preview_ready` was added, confirming the sequence meets the target.  

**Unresolved Cases:**  
- **Alternative Orders:** Independent installations (e.g., installing `Preview` earlier) might work if dependencies are satisfied, but this case does not test such scenarios.  
- **Prerequisite Conflicts:** The evidence does not clarify if components like `Runtime` or `Screen` are strictly required for `Preview`, though their installation precedes it.  

**Caveats:**  
- This sequence is validated for the given conditions but does not guarantee success in all scenarios. Other valid orders may exist if dependencies are explicitly met.  
- The starting stock’s emptiness necessitates all installations, whereas scenarios with pre-existing components might differ.
</trajectory_skill>

<trajectory_skill id="CU11-R12">


### Provisional Skill: Preview Installation Dependency  
**Supported Rules**:  
- **Prerequisite Check**: Installing `preview_ready` requires all dependent components to be installed first. Missing prerequisites (e.g., `layout_ready`, `text_ready`, or others) cause irreversible failure.  
- **Resource Management**: Each installation consumes 1 work unit. Installing unnecessary components (e.g., `glyph_ready`, `font_ready`) may deplete resources, risking failure for subsequent steps.  
- **Independent Reordering**: Legal installations (e.g., `text_ready`, `font_ready`) can be reordered, but dependencies must be resolved before `preview_ready`.  

**Observations**:  
- The trajectory failed at `install_preview` due to a **missing processing prerequisite**, confirmed by the `candidate_void` status.  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` (from starting stock), but these may not satisfy `preview_ready`'s dependencies.  
- The failure rules out the possibility of installing `preview_ready` without its prerequisites, even if other components are present.  

**Unresolved Cases**:  
- **Unknown Dependencies**: The exact prerequisites for `preview_ready` are not explicitly stated in the context, leaving alternative explanations (e.g., missing `layout_ready`, `pdf_ready`, or `raster_ready`).  
- **Resource Trade-offs**: Installing non-critical components (e.g., `glyph_ready`) may indirectly affect resource availability for critical steps.  

**Preserved Alternatives**:  
- `preview_ready` might depend on components not installed (e.g., `layout_ready`, `print_ready`).  
- The failure could stem from an unlisted prerequisite (e.g., a legal installation step omitted).  

**Applicability**: This skill applies to workflows requiring `preview_ready`, emphasizing dependency validation before installation.
</trajectory_skill>

<trajectory_skill id="CU11-R16">


### Provisional Skill: Sequential Component Installation with Prerequisite Checks  
**Supported Rules:**  
1. **Order Dependency:** Install components in a sequence that satisfies prerequisites. For example, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` were installed incrementally, suggesting dependencies (e.g., `text_ready` may be required for `layout_ready`).  
2. **Prerequisite Validation:** Before installing a component, ensure all its dependencies are present. The failure to install `preview_ready` (due to "missing_processing_prerequisite") indicates an untested possibility: `preview_ready` may require an unstated component (e.g., `screen_ready` or `print_ready`) or a specific order not observed in this case.  
3. **Resource Management:** Track work units and calls. Installing `raster_ready` consumed 5 work units (from 11 to 6), leaving sufficient units for subsequent steps.  

**Observations:**  
- The successful installation of `raster_ready` (step 5) confirms that prior components (`font_ready`, `glyph_ready`, `layout_ready`, `text_ready`, and `runtime_ready`) were valid prerequisites.  
- The failed `preview_ready` installation (step 6) rules out `raster_ready` as the missing prerequisite but leaves unresolved whether `preview_ready` requires an unstated dependency (e.g., `screen_ready` or `print_ready`).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unidentified. While the trajectory shows `preview_ready` was attempted after `raster_ready`, the failure suggests an unmet dependency not listed in the starting stock or earlier steps.  
- The sequence of installing non-target components (e.g., `font`, `glyph`, `text`, `layout`) may reflect hidden dependencies for the final target (`raster_ready`) or unrelated legal installations.  

**Applicability:**  
This skill applies to work orders requiring multiple component installations with explicit prerequisites. It does not establish a universal rule for all components but highlights the need to validate dependencies before installation.
</trajectory_skill>