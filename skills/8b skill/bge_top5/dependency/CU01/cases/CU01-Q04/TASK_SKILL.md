<trajectory_skill id="CU01-R06">


### Provisional Skill: Dependency Validation for Preview Installation  
**Supported Rules:**  
1. **Prerequisite Check:** Installing `preview_ready` requires prior installation of components not explicitly listed in the starting stock or earlier steps (e.g., `layout_ready`, `print_ready`, or `export_ready`).  
2. **Order Sensitivity:** Independent installations (e.g., `font_ready`, `text_ready`) do not fulfill dependencies for `preview_ready`, which failed due to a missing prerequisite.  
3. **Void Risk:** Installing `preview_ready` without its dependencies permanently voids the image, as observed in step 5.  

**Applicability:**  
- Valid for work orders requiring `preview_ready` where starting_stock does not include its dependencies.  
- Applicable when `preview_ready` is installed after components like `layout_ready` or `print_ready` (untested, but inferred from failure).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` is unspecified in the tools, leaving alternative explanations (e.g., `layout_ready` vs. `export_ready`).  
- The failure does not confirm or deny whether `preview_ready` depends on components outside the listed tools (e.g., external libraries).  

**Observations:**  
- Steps 1–4 installed `glyph_ready`, `raster_ready`, `font_ready`, and `text_ready` without voiding the image.  
- Step 5’s failure confirms that `preview_ready` cannot be installed without its prerequisites, but does not identify them.  
- The remaining calls and work units decreased as expected for valid installations, reinforcing that the failure was due to a prerequisite gap, not resource exhaustion.  

**Caveat:** A single failure does not establish a universal rule. `preview_ready` may require specific components (e.g., `layout_ready`) not installed in this case, but this remains untested.
</trajectory_skill>

<trajectory_skill id="CU01-R07">


### Skill: Layout Installation for Target Output  
**Supported Rules:**  
1. **Direct Installation:** Installing the `install_layout` tool directly produces `layout_ready`, fulfilling the required output for the task.  
2. **Sequential Dependencies:** Components installed prior to `layout_ready` (e.g., `runtime`, `glyph`, `font`, `text`) are non-essential for the final submission but may be part of a valid installation sequence.  
3. **Submission Condition:** Submission is valid only when `layout_ready` is present in `available_outputs`, confirmed by the terminal observation of `publication_accepted`.  

**Observations:**  
- The trajectory demonstrates that installing `layout_ready` directly achieves the task goal without requiring additional dependencies (e.g., `export_ready` or `pdf_ready`).  
- The order of prior installations (e.g., `runtime`, `glyph`, etc.) does not affect the success of the final submission, as the task only requires `layout_ready`.  

**Unresolved Cases:**  
- **Alternative Paths:** The evidence does not rule out scenarios where other components (e.g., `preview_ready`, `print_ready`) might be required for different work orders.  
- **Prerequisite Conflicts:** While no failures occurred in this case, installing `layout_ready` without prior components (e.g., `text_ready`) could theoretically void the image, but this was not tested here.  

**Applicability:**  
This skill applies to work orders explicitly requiring `layout_ready` as the sole target output. For tasks with additional dependencies, further analysis of `available_outputs` and `starting_stock` is necessary.
</trajectory_skill>

<trajectory_skill id="CU01-R08">


### Provisional Skill: **Install Required Components in Sequential Order Without Unnecessary Additions**

#### **Supported Rules**  
1. **Dependency Chain**: Install components in the order dictated by their prerequisites. For example, `layout_ready` may depend on `text_ready`, `glyph_ready`, and `font_ready` (as seen in the trajectory).  
2. **Avoid Redundant Installations**: Only install components explicitly required by the `required_output` (e.g., `layout_ready` in this case). Installing unrelated components (e.g., `preview_ready`, `raster_ready`) risks triggering failures due to missing prerequisites.  
3. **Single-Use Constraint**: Installing a component that is already present or installing with missing prerequisites voids the image. This applies to all tools, including `install_preview`.  

#### **Observations**  
- **Successful Steps**: Installing `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` sequentially worked, indicating these components are independent or have implicit dependencies.  
- **Failed Step**: Installing `preview_ready` failed due to a **missing prerequisite** (likely `raster_ready` or another component not yet installed). This rules out the possibility that `preview_ready` can be installed without its dependencies.  
- **Unresolved Case**: The trajectory included `install_raster` before `install_preview`, but `preview_ready` still failed. This suggests `raster_ready` alone is insufficient for `preview_ready`, or another prerequisite (e.g., `export_ready`, `screen_ready`) was missing.  

#### **Untested Possibilities**  
- **Alternative Dependencies**: `preview_ready` might require components not installed (e.g., `export_ready`, `screen_ready`, or a combination of `raster_ready` and `layout_ready`).  
- **Order Sensitivity**: The sequence of installing `raster_ready` before `preview_ready` might not align with the actual dependency hierarchy.  

#### **Applicability**  
This skill applies to work orders where the `required_output` is explicitly defined (e.g., `layout_ready`). It ensures minimal calls by avoiding unnecessary installations and adhering to prerequisite chains.  

#### **Caveats**  
- A single trajectory cannot confirm whether `preview_ready` requires additional components.  
- The failure of `install_preview` does not invalidate prior steps (e.g., `layout_ready` was successfully installed).  
- The skill assumes that the `required_output` is the sole target; deviations (e.g., installing `preview_ready`) may introduce risks.
</trajectory_skill>

<trajectory_skill id="CU01-R10">


### Skill: PDF Installation Prerequisites  
**Supported Rules**:  
- Installing `pdf_ready` requires prerequisite components not explicitly listed in the starting stock or earlier steps.  
- The failure of `install_pdf` in this case indicates a missing prerequisite, which could include components like `layout_ready`, `text_ready`, or others not installed (e.g., `font_ready`, `preview_ready`).  
- The presence of `runtime_ready` (from starting stock) does not satisfy the prerequisite for `pdf_ready`.  

**Observations**:  
- The trajectory shows `install_pdf` failed with a `missing_processing_prerequisite` error after installing `glyph_ready`, `raster_ready`, and `runtime_ready`.  
- No prior steps installed components like `layout`, `text`, or `export`, which might be dependencies for `pdf_ready`.  

**Unresolved Cases**:  
- The specific prerequisite for `pdf_ready` remains undetermined. While `runtime_ready` is present, it is insufficient.  
- Alternative explanations include missing dependencies (e.g., `layout`, `text`, or `export`) or an unlisted prerequisite.  

**Applicability**:  
This rule applies when attempting to install `pdf_ready` without verifying all potential dependencies. It does not establish an "always" or "never" rule but highlights the need to check for unlisted prerequisites in similar cases.
</trajectory_skill>

<trajectory_skill id="CU01-R13">


### Provisional Skill: Print Installation Dependency Sequence  
**Supported Rules:**  
- **Installation Order:** To achieve `print_ready`, install `runtime_ready`, `glyph_ready`, and `raster_ready` prior to `print_ready`. This sequence was validated in the observed trajectory.  
- **Independent Installations:** Components like `runtime`, `glyph`, and `raster` may be installed in any order relative to each other, as the example trajectory reordered them without failure.  
- **Submission Condition:** `print_ready` is the sole required output; other components (e.g., `font_ready`, `layout_ready`) are optional and do not affect task success.  

**Applicability:**  
- Valid for work orders requiring `print_ready` with no explicit prerequisite constraints.  
- Assumes `runtime`, `glyph`, and `raster` are prerequisites for `print` based on the observed success.  

**Unresolved Cases:**  
- **Alternative Dependencies:** Could `print_ready` depend on other components (e.g., `text_ready` or `preview_ready`) not tested here? The evidence does not rule this out.  
- **Order Flexibility:** Could `print_ready` be installed before `runtime` or `glyph` in other scenarios? The example does not confirm or deny this.  

**Observations:**  
- The trajectory successfully installed `print_ready` after `runtime`, `glyph`, and `raster`, with no irreversible failures.  
- No work units were exhausted, and submission was accepted, confirming the sequence’s validity in this context.  

**Note:** This skill is provisional and applies only to the observed conditions. Other installation orders or dependencies remain possible but untested.
</trajectory_skill>