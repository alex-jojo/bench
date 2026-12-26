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