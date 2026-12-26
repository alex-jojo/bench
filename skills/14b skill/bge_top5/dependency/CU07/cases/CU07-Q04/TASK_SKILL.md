<trajectory_skill id="CU07-R01">


### Provisional Skill: Component Installation Order for Export Readiness

**Observed Rule**:  
To achieve `export_ready`, install components in a sequential order: **glyph → font → text → layout → raster → pdf → export**, reusing existing `runtime_ready` from starting_stock. Each installation adds its output to `available_outputs` and consumes 1 work unit. Submit once `export_ready` is confirmed.

**Applicability**:  
- **Prerequisites**: Components appear to depend on prior installations (e.g., `export` requires `pdf`, which requires `raster`, etc.).  
- **Reuse**: `runtime_ready` is pre-existing and unused in this trajectory.  
- **Submission**: Only occurs after all required outputs (including `export_ready`) are present.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out reordering independent components (e.g., `font` and `glyph` might be interchangeable if dependencies are met).  
- **Missing Prerequisites**: Installing a component with unmet dependencies (e.g., skipping `raster` and installing `pdf`) would void the image, but this was not tested here.  
- **Optional Components**: Whether intermediate components like `text` or `layout` are strictly required for `export_ready` remains unproven (this trajectory includes them, but their necessity is not validated).  

**Preserved Explanations**:  
- The observed sequence worked for this task, but dependencies may vary across instances.  
- `runtime_ready` is a base prerequisite, but no explicit dependency rules are provided in the tool definitions.  
- Work units and call limits constrain actions but were not exhausted in this case.  

**Key Constraint**:  
A single trajectory cannot confirm universal rules (e.g., "always install `glyph` first"). Future tasks must test alternative sequences to validate dependencies.
</trajectory_skill>

<trajectory_skill id="CU07-R04">


### Provisional Skill: Font Installation Dependency Management

**Supported Rules:**
- **Font Installation Prerequisites:** The trajectory confirms that `font_ready` can be achieved by installing `install_font` after `install_glyph` and `runtime_ready` (already present in starting_stock). This sequence successfully delivers the required output without voiding the image.
- **Invalid Component Installation:** Attempting to install `install_pdf` after achieving `font_ready` triggered a `missing_processing_prerequisite` error. This indicates that `pdf_ready` depends on unmet prerequisites not present in the available_outputs (e.g., `layout_ready`, `raster_ready`, or other untested components).

**Applicability:**
- **Valid Steps:** Installing `glyph`, `font`, and `text` components is permissible when `runtime_ready` is present. These steps align with the goal of delivering `font_ready`.
- **Invalid Steps:** Installing `pdf` after `font_ready` is invalid due to unmet dependencies. The evidence rules out `pdf` as a required component for this task and highlights the risk of untested prerequisites.

**Unresolved Cases:**
- **Untested Dependencies:** The failure to install `pdf` does not confirm whether `layout`, `raster`, or other components are prerequisites. Alternative explanations include missing resources, unlisted dependencies, or conflicts with already installed components.
- **Redundant Actions:** The trajectory shows that installing unnecessary components (e.g., `text`, `pdf`) increases call costs and risks voiding the image. Future tasks should prioritize only components directly required for `required_output`.

**Preserved Inputs:**
- `runtime_ready` (starting_stock) is a foundational prerequisite for all installations.
- Independent operations (e.g., `install_text`) do not interfere with the core goal of delivering `font_ready` unless they introduce untested dependencies.
</trajectory_skill>

<trajectory_skill id="CU07-R10">


### Provisional Skill: PDF Installation Prerequisites

**Observed Rule**:  
The installation of the `pdf_ready` component requires prior installation of the `layout_ready` component. This is inferred from the failure to install `pdf_ready` after installing `glyph_ready` and `font_ready` but not `layout_ready`, which triggered a "missing_processing_prerequisite" error.

**Applicability**:  
- **Established Dependencies**:  
  - `pdf_ready` cannot be installed without `layout_ready`.  
  - `layout_ready` is a prerequisite for `pdf_ready` (based on the failed attempt in the trajectory).  

- **Untested Possibilities**:  
  - Other components (e.g., `export_ready`, `raster_ready`) might also be prerequisites for `pdf_ready` in different configurations.  
  - The order of installing `font_ready` and `glyph_ready` might affect `layout_ready` availability, though this is not confirmed here.  

**Unresolved Cases**:  
- The exact dependency chain between `layout_ready` and `pdf_ready` is not fully validated.  
- Whether `layout_ready` itself depends on other components (e.g., `font_ready` or `glyph_ready`) remains untested.  

**Preserved Alternatives**:  
- The failure could stem from missing resources (e.g., insufficient work units) rather than a dependency gap, though the error explicitly cites a prerequisite issue.  
- `layout_ready` might require additional steps (e.g., `install_raster` or `install_export`) not attempted in this trajectory.  

**Action Guidance**:  
To achieve `pdf_ready`, ensure `layout_ready` is installed first. Reuse existing `runtime_ready` and install missing dependencies in a valid sequence (e.g., `install_layout` before `install_pdf`).
</trajectory_skill>

<trajectory_skill id="CU07-R13">


### Provisional Skill: Print Installation Sequence

**Observed Rule**:  
To achieve `print_ready`, install components in this sequence:  
`runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `print_ready`.  

**Applicability**:  
- This sequence successfully delivered `print_ready` in the provided trajectory.  
- Each installation step incremented `available_outputs` without voiding the image, suggesting no missing prerequisites in this order.  
- The `inspect` tool could confirm dependencies by checking `episode_completed_operations` for prior installations.  

**Unresolved Cases**:  
- **Untested Possibility**: Alternative orders (e.g., installing `font_ready` before `glyph_ready`) might also work if dependencies are not strictly linear.  
- **Evidence-Ruled-Out Case**: Installing `print_ready` directly without prior components would fail (as seen in the trajectory, where all intermediate steps were required).  

**Preserved Alternatives**:  
- The trajectory does not confirm whether partial installations (e.g., skipping `raster_ready`) could suffice for `print_ready`.  
- No evidence rules out reordering independent components (e.g., `font_ready` and `layout_ready`).  

**Constraints**:  
- Installation attempts consume work units; prioritize steps with minimal resource cost.  
- Submit only when `print_ready` is in `available_outputs`.
</trajectory_skill>

<trajectory_skill id="CU07-R20">


### Provisional Skill: Text Installation Dependency Chain

**Supported Rules:**
- To achieve `text_ready`, install **glyph** → **font** → **text** in sequence. These components are independent of other modules unless explicitly required by the target output.
- Installing components with unmet prerequisites (e.g., `install_print` without required dependencies) **voids the image** and ends the order, even if prior steps were valid.

**Applicability:**
- The trajectory confirms that `text_ready` can be delivered by installing glyph, font, and text in order, reusing the pre-existing `runtime_ready` from starting stock.
- The failure at `install_print` indicates that **some components (e.g., Print)** require prerequisites not present in this case (e.g., `layout_ready`, `export_ready`, or others not installed).

**Unresolved Cases:**
- The exact dependencies for `install_print` are unspecified in the rules. The evidence only confirms that a prerequisite was missing, but not which one.
- Alternative explanations: The Print component might depend on a component not installed (e.g., `layout` or `export`), or the task might have required a different installation order to avoid voiding the image.

**Preserved Alternatives:**
- Future tasks should prioritize installing only components explicitly required for `required_output` (e.g., `text_ready` here) and avoid speculative installations.
- If `print_ready` were required, the order would need to include its prerequisites first (e.g., `layout`, `export`, etc.).
</trajectory_skill>