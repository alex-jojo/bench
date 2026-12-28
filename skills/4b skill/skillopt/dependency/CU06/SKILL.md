

### Installation Prerequisite Rule
If the component to be installed has any prerequisites that are not already installed, the installation fails and voids the image.

**Conditions**: 
- The component being installed is locked and requires specific prerequisites.
- All prerequisites must be present in available_outputs before installation.
- If any prerequisite is missing, the installation action is invalid and voids the image.

### Required Output Dependency Rule
To install a component as the required_output, all components in its dependency chain must be installed first.

**Conditions**: 
- The required_output component has dependencies that must be installed before it.
- If any dependency is missing, the installation of the required_output is invalid and voids the image.

If installing a component, all prerequisites must be already installed. Otherwise, the installation fails with 'missing_processing_prerequisite' error. Prerequisites are defined by the component's tool description and available_outputs at the time of installation.

Ordered decisions: install_runtime, install_glyph, install_font, install_required_component, submit_installation

Conditions: required_component is not already ready, no missing prerequisites, required_output must be installed last before submission.
