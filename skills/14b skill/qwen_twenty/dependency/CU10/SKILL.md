<trajectory_skill id="CU10-R01">


### Provisional Skill: Export Component Installation Sequence

**Supported Rules:**
- To achieve `export_ready`, the trajectory shows a sequence requiring:  
  `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_raster` → `install_pdf` → `install_export`.  
- Each installation step incrementally builds prerequisites for the final `export_ready` output.  
- Submission (`submit_installation`) is valid only after all required components are installed and `export_ready` is confirmed.  

**Applicability:**  
- This sequence applies when the initial state has no pre-installed components (`starting_stock` empty).  
- The order suggests dependencies: `runtime_ready` is foundational, followed by `glyph`, `font`, `text`, `raster`, `pdf`, and finally `export`.  

**Unresolved Cases:**  
- The evidence does **not** rule out alternative installation orders (e.g., reordering `install_raster` and `install_pdf`).  
- It is **untested** whether subsets of these components could suffice for `export_ready` in other contexts.  
- No information is provided about dependencies between components (e.g., whether `pdf_ready` is strictly required for `export_ready`).  

**Observations from the Trajectory:**  
- All intermediate installations (`runtime_ready`, `glyph_ready`, etc.) were confirmed via `available_outputs` before proceeding.  
- The final submission succeeded only after `export_ready` was explicitly listed in `available_outputs`.  
- No irreversible failures occurred, indicating the sequence was valid for this specific work order.  

**Preserved Alternatives:**  
- Other components (e.g., `preview_ready`, `print_ready`) were not involved here but might be required for different `required_output` goals.  
- The role of `work_units` and `remaining_calls` in prioritizing steps remains unexplored in this case.
</trajectory_skill>

<trajectory_skill id="CU10-R02">


### Provisional Skill: Export Prerequisite Dependency

**Observed Conditions**  
- Installing `export_ready` failed with a "missing_processing_prerequisite" error after installing `font_ready` and `glyph_ready`, despite `runtime_ready` being present in the starting stock.  
- The trajectory confirms that `export_ready` cannot be installed without fulfilling an unspecified prerequisite, which was not met in this case.  

**Established Rules**  
- **Dependency Requirement**: `export_ready` depends on at least one additional unmet prerequisite beyond `runtime_ready`. This could involve another component (e.g., `layout_ready`, `pdf_ready`) or a specific installation order.  
- **Irreversible Failure**: Attempting to install a component with missing prerequisites permanently voids the image and ends the order.  

**Untested Possibilities**  
- The missing prerequisite might be a component not installed in this trajectory (e.g., `layout_ready`, `raster_ready`).  
- The prerequisite could involve a specific sequence of installations (e.g., `export_ready` requiring `font_ready` to be installed *after* `layout_ready`).  

**Alternative Explanations**  
- The failure might stem from a non-component dependency (e.g., insufficient work units, resource constraints).  
- The prerequisite could be a combination of components or a conditional rule not explicitly listed in the tool descriptions.  

**Preserved Scope**  
- Avoid assuming `export_ready` requires any specific component (e.g., `layout_ready`) without further evidence.  
- Reuse `runtime_ready` and inspect available outputs before attempting `export_ready` again.
</trajectory_skill>

<trajectory_skill id="CU10-R03">


### Provisional Skill: Font Installation Dependency Inference

**Observed Rule:**  
In this instance, installing the `Font` component required prior installation of `Runtime` and `Glyph` components. The successful sequence (`install_runtime` → `install_glyph` → `install_font`) suggests these may be prerequisites for `font_ready`, though dependencies are not explicitly documented in the tool definitions.

**Applicability:**  
- **Supported Rule:** When `font_ready` is the target, installing `runtime_ready` and `glyph_ready` first may be necessary to avoid irreversible failure.  
- **Unresolved Cases:** No evidence confirms universal dependencies (e.g., whether `font_ready` *always* requires `runtime_ready` or if alternative paths exist).  

**Evidence Analysis:**  
- **Confirmed:** Installing `font_ready` without prior `runtime_ready` or `glyph_ready` would have failed here (as observed in this trajectory).  
- **Untested Possibility:** Other installation orders (e.g., `install_font` first) might succeed if dependencies differ, but this case rules out such an approach here.  

**Preserved Alternatives:**  
- The tools do not specify dependencies, so other trajectories may require different prerequisites or none at all.  
- The success here could reflect coincidental ordering rather than a strict dependency chain.  

**Action Guidance:**  
Reuse completed outputs (e.g., `runtime_ready`, `glyph_ready`) when targeting `font_ready`, but verify dependencies in future cases through inspection or experimentation.
</trajectory_skill>

<trajectory_skill id="CU10-R04">


### Provisional Skill: Font Installation Prerequisites and Submission Timing

**Supported Rules:**
- **Font Installation Independence:** Installing `install_font` directly produces `font_ready` without requiring prior components beyond `runtime_ready` (already present in starting_stock). This was confirmed when `install_font` succeeded in Step 2, achieving the required output.
- **Submission Timing:** Once `font_ready` is achieved (Step 2), the task should be submitted immediately using `submit_installation` to avoid unnecessary actions that risk voiding the image. Delaying submission until Step 4 introduced an invalid dependency (PDF installation) that caused failure.

**Applicability:**
- This skill applies to work orders where `font_ready` is the sole required output and `runtime_ready` is preloaded. It emphasizes minimalism: install only the required component and submit immediately.

**Unresolved Cases:**
- **Untested Dependencies:** The trajectory does not confirm whether other components (e.g., `text_ready` or `glyph_ready`) have implicit dependencies on `font_ready` or vice versa. These could be tested in future tasks.
- **Prerequisite Ambiguity:** The failure in Step 4 (`install_pdf`) was due to a "missing_processing_prerequisite," but the specific missing component is unspecified. Further evidence is needed to identify this prerequisite.

**Observations:**
- The trajectory establishes that `install_font` is a valid, standalone step for achieving `font_ready`.
- The evidence rules out installing components with unmet prerequisites (e.g., `install_pdf` without its dependencies) as a safe practice.
</trajectory_skill>

<trajectory_skill id="CU10-R05">


### Provisional Skill: Glyph Installation Sequence

**Observed Rule:**  
When starting with no pre-installed components, installing the `Runtime` component first enables subsequent installation of the `Glyph` component. This sequence successfully achieved the required output `glyph_ready` in the given task.

**Applicability:**  
- **Required Output:** If the target is `glyph_ready` and no components are initially available, install `Runtime` first, then `Glyph`.  
- **Resource Constraints:** The initial work units (11) allowed for two installations (Runtime and Glyph) and submission.  

**Unresolved Cases:**  
- **Dependency Assumption:** The evidence does not explicitly confirm that `Runtime` is a prerequisite for `Glyph`. Alternative explanations (e.g., `Runtime` being a base component for all installations) remain possible.  
- **Alternative Paths:** It is untested whether `Glyph` could be installed directly if `Runtime` were already present or if other components (e.g., `Layout`, `Font`) could serve as prerequisites.  

**Preserved Explanations:**  
- The successful outcome supports the sequence `install_runtime → install_glyph`, but this does not rule out other valid orders if dependencies or starting conditions differ.  
- The task’s success may have relied on `Runtime` being a foundational component, though this is inferred rather than explicitly stated in the tool definitions.  

**Key Observations from Trajectory:**  
1. `install_runtime` was executed first, producing `runtime_ready`.  
2. `install_glyph` was executed next, producing `glyph_ready`.  
3. Submission succeeded after both components were ready.  

**Untested Possibility:**  
- Whether `Glyph` could be installed directly without first installing `Runtime` (if `Runtime` is not a strict prerequisite).  

**Evidence-Ruled-Out Possibility:**  
- Installing `Glyph` without `Runtime` when starting from zero components (since the trajectory’s success relied on installing `Runtime` first).  

**Note:** A single trajectory cannot establish universal dependencies. Further testing is needed to confirm if `Runtime` is a mandatory prerequisite for `Glyph` or other components.
</trajectory_skill>

<trajectory_skill id="CU10-R06">


### Provisional Skill: Prerequisite Dependency Verification for Component Installation

**Observations from the Trajectory:**
- Installing `glyph_ready` succeeded as the starting stock included `runtime_ready`, which may be a prerequisite.
- Subsequent installations of `font`, `layout`, and `text` did not trigger failures, suggesting no immediate dependencies between these components.
- Attempting to install `preview_ready` resulted in a `missing_processing_prerequisite` error, voiding the image. This indicates that `preview` depends on a component not present in the available outputs (e.g., `raster`, `export`, or `screen`).

**Supported Rules:**
1. **Prerequisite Check Mandatory:** Installing a component (e.g., `preview`) requires verifying that all its dependencies are already present in `available_outputs`. Failure to do so voids the image.
2. **Minimal Installation Scope:** Only components explicitly required for `required_output` (e.g., `glyph_ready`) should be prioritized. Installing unrelated components (e.g., `preview`) risks unnecessary failures.

**Unresolved Cases:**
- The exact dependencies for `preview` are unspecified. While the evidence rules out `preview` being installable without its prerequisites, alternative explanations (e.g., missing work units, incorrect installation order) are not fully excluded by this single example.

**Preserved Alternatives:**
- If `preview` required a component not listed (e.g., `raster`), the trajectory does not confirm this. Further testing would be needed to validate such dependencies.
</trajectory_skill>

<trajectory_skill id="CU10-R07">


### Provisional Skill: Layout Installation Sequence

**Observed Rule**:  
To achieve `layout_ready`, the components **Runtime**, **Glyph**, and **Font** must be installed in sequence before installing **Layout**. This order was validated in the trajectory where each prerequisite installation (Runtime → Glyph → Font → Layout) succeeded without voiding the image.

**Applicability**:  
- **Required Output**: `layout_ready` depends on prior installation of Runtime, Glyph, and Font.  
- **Resource Management**: Installing components in this order preserves work units and avoids irreversible failure.  
- **Submission**: Only after all dependencies are met (including `layout_ready`) can `submit_installation` be safely called.

**Unresolved Cases**:  
- **Alternative Orders**: The trajectory does not test whether reordering (e.g., Font → Glyph) or skipping intermediate steps (e.g., installing Layout directly after Runtime) would fail or succeed.  
- **Optional Components**: No evidence confirms whether other components (e.g., `export_ready`, `preview_ready`) are required for `layout_ready` or if they can be omitted.  
- **Prerequisite Logic**: The dependency chain (Runtime → Glyph → Font → Layout) is inferred from the trajectory but not explicitly stated in the tool descriptions.  

**Preserved Explanations**:  
- The trajectory confirms that installing components in the observed sequence works for this task.  
- Installing a component with unmet prerequisites (e.g., Layout without Font) would likely fail, but this was not tested here.  
- The success of this sequence does not rule out other valid paths for achieving `layout_ready` in different contexts.
</trajectory_skill>

<trajectory_skill id="CU10-R08">


### Provisional Skill: **Submit Immediately Upon Required Output Completion**

**Supported Rules & Observations:**  
- The required output `layout_ready` was achieved in **step 4** (after installing `install_layout`). At this point, all prerequisites for the task ("Deliver the workstation with Layout ready") were satisfied.  
- The trajectory continued with unnecessary installations (`install_screen`, `install_export`), which consumed work units and introduced a **missing_processing_prerequisite** error when installing `export`. This suggests that installing components beyond the required output risks violating dependencies or exhausting resources.  

**Applicability:**  
- Submit via `submit_installation` **as soon as** `layout_ready` is confirmed (step 4). Further installations are unnecessary and hazardous.  

**Unresolved Cases:**  
- The dependency graph for `export` is unclear. The error "missing_processing_prerequisite" may stem from unmet dependencies (e.g., missing `runtime_ready` or other components), but this was not explicitly documented in the trajectory.  
- Alternative explanations: The task might have required additional components (e.g., `export`), but the initial instructions explicitly stated the goal was only `layout_ready`.  

**Preserved Alternatives:**  
- If `layout_ready` alone suffices, submission at step 4 is optimal. If additional outputs were required, the trajectory’s failure highlights the need to validate dependencies before installing non-critical components.
</trajectory_skill>

<trajectory_skill id="CU10-R09">


### Provisional Skill: PDF Component Installation Sequence

**Supported Rule:**  
To achieve `pdf_ready`, install components in the following order:  
1. **Runtime** (foundational prerequisite)  
2. **Glyph**, **Font**, **Text**, **Raster** (interdependent mid-tier components)  
3. **PDF** (final target component)  

**Applicability:**  
- This sequence succeeded in the observed trajectory (`CU10-R09`) with no irreversible failures.  
- The order suggests dependencies: `runtime_ready` must be installed first, followed by glyph/font/text/raster (which may have interdependencies not explicitly tested here), and finally `pdf_ready`.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative orders (e.g., installing `font` before `runtime`) or skipping non-critical components (e.g., `glyph`) might still work but were not tested in this case.  
- **Evidence-Ruled-Out Cases:** Installing `pdf` without prior installation of `runtime` (or other mid-tier components) would fail, as the trajectory voided the image only when prerequisites were missing.  

**Preserved Alternatives:**  
- The trajectory does not confirm whether `glyph`, `font`, `text`, or `raster` are strictly required for `pdf_ready` (e.g., `raster` might be optional in other scenarios).  
- Independent installations (e.g., `install_screen` or `install_export`) were not tested here and could be reordered without conflict.  

**Observations from Trajectory:**  
- All steps used `install_*` tools directly, without prior inspection, suggesting the sequence was pre-determined.  
- Submission succeeded only after all required outputs (`pdf_ready`) were explicitly produced.  

**Note:** This rule applies to this instance but cannot be generalized as an "always" rule without further testing.
</trajectory_skill>

<trajectory_skill id="CU10-R10">


### Provisional Skill: PDF Installation Prerequisites

**Observed Rule:**  
The `install_pdf` tool requires the `layout_ready` output to be present before execution. This is inferred from the failure of step 4, where `install_pdf` triggered a `missing_processing_prerequisite` error despite `font_ready`, `glyph_ready`, and `runtime_ready` being available. The absence of `layout_ready` in the `available_outputs` list at step 4 confirms this dependency.

**Applicability:**  
In this instance, the PDF component depends on the Layout component being installed first. The trajectory shows that installing `font` and `glyph` alone was insufficient to satisfy PDF's prerequisites.

**Unresolved Cases:**  
- Whether other components (e.g., `raster_ready`, `screen_ready`) might also be prerequisites for PDF.  
- Whether `layout_ready` is a universal prerequisite for PDF across all work orders or context-specific to this case.  

**Alternative Explanations Preserved:**  
The evidence does not rule out the possibility that additional prerequisites (e.g., `text_ready` or `preview_ready`) might also be required, or that the failure was due to an unrelated resource constraint (e.g., work units). However, the absence of `layout_ready` is the only directly observed missing condition.  

**Actionable Insight:**  
To install PDF successfully, ensure `layout_ready` is present in `available_outputs` before invoking `install_pdf`. Reuse existing outputs (e.g., `runtime_ready`) and prioritize installing missing dependencies in the order implied by the error feedback.
</trajectory_skill>

<trajectory_skill id="CU10-R11">


### Provisional Skill: Preview Installation Dependency Chain

**Observed Rule**:  
To achieve `preview_ready`, the sequence **Runtime → Glyph → Font → Layout → Screen → Preview** must be installed in order. Each prior component's output (`runtime_ready`, `glyph_ready`, etc.) is a prerequisite for the next installation. This order was validated in the trajectory where all steps succeeded without voiding the image.

**Applicability**:  
- **Required Output**: `preview_ready` necessitates installing all preceding components in the observed sequence.  
- **Resource Constraints**: Installation attempts consume work units (1 per step). The trajectory used 6 steps (Runtime, Glyph, Font, Layout, Screen, Preview) and 1 submission, costing 6 work units (leaving 5 unused).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not confirm whether reordering components (e.g., installing `font_ready` before `glyph_ready`) would succeed. The rules allow independent installations to be reordered, but this case only tested one sequence.  
- **Missing Prerequisites**: Installing `preview_ready` directly without prior components would void the image, but this was not explicitly tested here.  

**Preserved Alternatives**:  
- Other dependency chains (e.g., installing `layout_ready` before `font_ready`) might work if they satisfy hidden prerequisites.  
- The trajectory did not test whether partial installations (e.g., skipping `screen_ready`) could still achieve `preview_ready`.  

**Conclusion**:  
This trajectory establishes a functional dependency chain for `preview_ready` but does not prove it is the only valid sequence. Future tasks should test alternative orders to confirm or refute this provisional rule.
</trajectory_skill>

<trajectory_skill id="CU10-R12">


### Provisional Skill: Preview Installation Dependency

**Supported Rule:**  
To install the `preview_ready` component, the `layout_ready` prerequisite must be installed first. The trajectory shows that installing `preview` without `layout_ready` caused a `missing_processing_prerequisite` failure, voiding the image.

**Applicability:**  
- **Established:** The evidence rules out installing `preview` without `layout_ready`.  
- **Untested:** Whether other components (e.g., `raster_ready`, `export_ready`) are also prerequisites for `preview` remains unverified.  

**Unresolved Cases:**  
- The dependency graph for `preview` is not fully specified. While `layout_ready` is confirmed as a prerequisite, the system may require additional components not tested in this instance.  

**Preserved Inputs/Operations:**  
- Reuse `runtime_ready` from `starting_stock`.  
- Install `layout_ready` before attempting `preview`.  
- Avoid redundant installations (e.g., `font`, `glyph`, `text` were installed but unrelated to the failure).  

**Goal Scope:**  
Focus on installing only the minimal required components (`layout`, `preview`) to achieve `preview_ready` without voiding the image.
</trajectory_skill>

<trajectory_skill id="CU10-R13">


### Provisional Skill: Print Installation Dependency Sequence

**Supported Rule:**  
To achieve `print_ready`, install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` in sequence before installing `print_ready`. This order was observed in the successful trajectory where each prerequisite component was installed prior to `print_ready`, ensuring no irreversible failure.

**Applicability:**  
- **Observed Steps:** The trajectory installed `runtime`, `glyph`, `font`, `text`, `raster`, and finally `print`, with each step adding to `available_outputs` without voiding the image.  
- **Resource Constraints:** The order reused outputs incrementally, preserving work units and calls, aligning with the instruction to minimize calls.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative dependency orders (e.g., installing `raster` after `print`) are untested and could fail if prerequisites are missing.  
- **Evidence-Ruled-Out Cases:** Installing `print` without prior installation of `runtime`, `glyph`, `font`, `text`, or `raster` would void the image (as per the irreversible failure rule).  

**Preserved Alternatives:**  
Other dependency chains (e.g., `runtime` → `layout` → `print`) might exist but were not validated in this case. The example does not confirm or rule out non-linear installation paths.  

**Key Constraint:**  
Installation is single-use; attempting to reinstall a component already in `available_outputs` would void the image.
</trajectory_skill>

<trajectory_skill id="CU10-R14">


### Provisional Skill: Print Installation Prerequisite Dependency

**Observed Conditions**:  
- The trajectory attempted to install `print_ready` after installing `glyph`, `font`, `layout`, and `text`, but the installation failed with a "missing_processing_prerequisite" error.  
- The initial state included `runtime_ready`, and all intermediate installations (glyph, font, layout, text) completed successfully without voiding the image.  

**Established Rule**:  
- Installing `print_ready` requires prerequisites beyond the installed components (`glyph`, `font`, `layout`, `text`, `runtime`). The failure indicates a missing dependency critical for `print_ready` activation.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: The specific missing prerequisite (e.g., `raster`, `export`, or another component) is unknown. The trajectory does not confirm whether installing additional components (e.g., `raster_ready`) would resolve the dependency.  
- **Ruled Out**: The failure was not caused by redundant installations, resource exhaustion, or invalid action formatting. The error explicitly points to a missing prerequisite, not a system constraint or order violation.  

**Alternative Explanations Preserved**:  
- The missing prerequisite could be a non-installed component (e.g., `raster`, `export`) or an unmet configuration condition. The evidence does not confirm which dependency is unmet.  

**Applicability**:  
- Future tasks requiring `print_ready` must verify all potential prerequisites (e.g., `raster`, `export`, or others) are installed before attempting `install_print`. Independent installations may need reordering to satisfy dependencies.  

**Unresolved Cases**:  
- No evidence confirms whether installing `raster` or `export` would resolve the prerequisite gap. A single trajectory cannot establish an "always" rule for dependencies.
</trajectory_skill>

<trajectory_skill id="CU10-R15">


### Provisional Skill: Raster Installation Sequence

**Observed Rule:**  
To deliver a workstation with `raster_ready`, install components in the sequence:  
`install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_raster`, followed by `submit_installation`. This sequence achieved success in the provided trajectory by progressively building prerequisites for `raster_ready`.

**Applicability:**  
- The observed steps confirm that installing `runtime_ready` first (likely a foundational dependency) and subsequent components (`glyph`, `font`, `text`) enables `raster_ready` installation.  
- Submission succeeds only after all required outputs (including `raster_ready`) are available.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `raster_ready` be installed directly without prior steps? The trajectory does not test this, but the rules state installing with missing prerequisites voids the image.  
- **Alternative Explanations:** The order of `glyph`, `font`, and `text` might be reorderable (as independent legal installations may be reordered). Fewer components might suffice if some are optional, but this is unverified.  

**Constraints Preserved:**  
- Installation attempts consume work units and calls.  
- Submit only when `raster_ready` is explicitly in `available_outputs`.  
- Reusing supplied outputs (e.g., `runtime_ready`) avoids redundant steps.  

**Note:** This sequence is provisional. A single trajectory cannot confirm universal dependencies, and alternative paths (e.g., skipping `glyph` or `text`) remain plausible unless ruled out by additional evidence.
</trajectory_skill>

<trajectory_skill id="CU10-R16">


### Provisional Skill: Raster Dependency Chain Identification

**Observed Conditions:**
- The initial state included `runtime_ready` but not `raster_ready`.
- Sequential installations of `glyph`, `font`, `text`, `layout`, and `screen` were attempted before `pdf`.
- The `install_pdf` action triggered a **permanent image void** due to a **missing processing prerequisite**, indicating a dependency chain not satisfied by prior steps.

**Established Rules:**
- Installing components unrelated to the target output (`raster_ready`) does not fulfill the work order.
- The failure at `install_pdf` confirms that **PDF requires prerequisites not met by the installed components** (e.g., missing dependencies like `raster_ready` or `export_ready`).

**Untested Possibilities:**
- The `raster_ready` component may have dependencies (e.g., `layout_ready` or `runtime_ready`) that were already satisfied but not directly installed.
- The task could have succeeded by **installing `raster` directly** instead of unrelated components.

**Alternative Explanations:**
- The failure might stem from an untested assumption that `pdf` installation indirectly enables `raster_ready`, which is not supported by the evidence.
- The required output (`raster_ready`) may require **no additional installations** if already present, but the trajectory did not test this. 

**Actionable Insight:**
Prioritize installing components explicitly required for `raster_ready` (e.g., `raster` itself) rather than unrelated tools. Avoid assuming dependencies between non-target components.
</trajectory_skill>

<trajectory_skill id="CU10-R17">


### Provisional Skill: Screen Installation Sequence

**Supported Rule**:  
To deliver a workstation with `screen_ready`, install components in the order:  
`runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `screen_ready`, followed by submission.  

**Applicability**:  
- Observed in trajectory CU10-R17: Each installation step added a new output to `available_outputs` without voiding the image.  
- Submission succeeded only after all required components (`screen_ready`) were installed.  

**Unresolved Cases**:  
- **Untested Possibility**: Alternative installation orders (e.g., `layout_ready` before `font_ready`) may also succeed but were not tested here.  
- **Ruled Out**: Installing a component twice (e.g., re-installing `runtime_ready`) would void the image (per instructions), but this was not attempted.  

**Preserved Alternatives**:  
- Dependency chains beyond the observed sequence (e.g., prerequisites for `glyph_ready`) are unspecified.  
- Work units and resource constraints (e.g., `work_units` depletion) were not limiting factors in this case.  

**Observations Cited**:  
Steps 1–5 installed components incrementally, with `available_outputs` expanding sequentially. Submission (step 6) occurred only after `screen_ready` was confirmed.
</trajectory_skill>

<trajectory_skill id="CU10-R18">


### Provisional Skill: Screen Installation Dependency

**Observed Rule**:  
The `install_screen` tool requires the `layout_ready` output to be present before execution. This is inferred from the terminal failure (`missing_processing_prerequisite`) when attempting to install `screen_ready` after only `runtime_ready`, `font_ready`, and `glyph_ready` were available.

**Applicability**:  
In this case, the absence of `layout_ready` in the `available_outputs` list during the `install_screen` attempt directly caused the irreversible failure. The trajectory confirms that installing `screen` without `layout` is invalid under the system's rules.

**Unresolved Cases**:  
- No evidence confirms whether other components (e.g., `preview_ready`, `print_ready`) might also be prerequisites for `screen_ready`.  
- The dependency hierarchy for `layout_ready` itself (e.g., what it depends on) remains untested.  

**Preserved Alternatives**:  
The failure does not rule out the possibility that `layout_ready` could be generated by a different sequence of installations (e.g., via `install_layout` after other steps). However, the evidence definitively rules out installing `screen` without `layout`.  

**Actionable Insight**:  
To fulfill a `screen_ready` target, ensure `layout_ready` is explicitly installed or already present in `starting_stock`. Reordering steps to prioritize `install_layout` before `install_screen` would avoid voiding the image.
</trajectory_skill>

<trajectory_skill id="CU10-R19">


### Provisional Skill: Text Installation Dependency Chain

**Observed Rule**:  
To achieve `text_ready`, the Runtime, Glyph, and Font components must be installed in sequence prior to installing Text. The trajectory shows this order (`install_runtime` → `install_glyph` → `install_font` → `install_text`) successfully produced `text_ready` with no irreversible failures.

**Applicability**:  
This sequence is valid for this instance, as it aligns with the required output `text_ready` and adheres to the rule of installing only missing components. The `inspect` tool would confirm prior installations if needed.

**Unresolved Cases**:  
- **Untested Possibilities**: The trajectory does not confirm whether alternative orders (e.g., `install_font` before `install_glyph`) would also succeed. Reordering independent components may be permissible under "legal installations may be reordered" (common_instructions).  
- **Evidence-Ruled-Out Cases**: Installing Text without Runtime, Glyph, or Font is invalid here, as the trajectory shows these components were prerequisites. However, this does not prove they are *always* required (e.g., other dependencies or supplier configurations might exist).  

**Preserved Alternatives**:  
- The required output `text_ready` might depend on a subset of {Runtime, Glyph, Font} in this case, but the trajectory does not test minimal subsets.  
- The `inspect` tool could clarify earlier processing steps if the order of installation were ambiguous.  

**Note**: This skill applies only to this instance. Future tasks must validate dependencies independently, as a single trajectory cannot establish universal rules.
</trajectory_skill>

<trajectory_skill id="CU10-R20">


### Provisional Skill: Text Installation Prerequisites

**Supported Rules:**
- To achieve `text_ready`, install `install_text` **after** `install_glyph` and `install_font` (observed in steps 1–3).
- Installing components with unmet prerequisites (e.g., `install_screen` without required dependencies) **voids the image** (evidenced by irreversible failure in step 4).
- Submission should occur **immediately after** `text_ready` is confirmed, as further installations risk voiding the image (step 4 shows failure after unnecessary installation).

**Applicability:**
- This sequence applies when `runtime_ready` is preloaded (as in `starting_stock`) and `text_ready` is the sole required output.
- Independent installations (e.g., `install_glyph`, `install_font`) may be reordered, but dependencies must be resolved before installing `text_ready`.

**Unresolved Cases:**
- The exact prerequisites for `install_screen` (or other components) are not tested here. The evidence only rules out installing `install_screen` without its dependencies, but alternative explanations for its failure (e.g., resource exhaustion) are not excluded. 
- No evidence confirms whether `text_ready` depends on `glyph_ready` or `font_ready` (they may be optional or coincidental in this case). 

**Observations:**
- Steps 1–3 successfully produced `text_ready` via `install_text`, but step 4’s attempt to install `install_screen` triggered a void due to missing prerequisites. This confirms that **untested components must not be installed** after meeting the required output.
</trajectory_skill>