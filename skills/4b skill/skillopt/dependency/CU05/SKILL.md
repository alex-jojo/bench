

### Rule: Required Output Submission
If the required_output is installed and all prerequisites are met, the user must submit_installation. Installing any other component after required_output is installed voids the image and ends the order.

**Conditions**: required_output is installed and no further components are needed.
**Effect**: submit_installation is mandatory; other installations are invalid.

### Rule: Prerequisite Check for Installation
Before installing a component, all prerequisites must be met. Installing a component that is already ready or with missing prerequisites voids the image and ends the order.

**Conditions**: Component is already ready or prerequisites are unmet.
**Effect**: Installation voids the image and ends the order.

### Rule: Component Dependency Ordering
Components must be installed in an order that satisfies all dependencies. Installing a component without meeting its prerequisites voids the image and terminates the work order.

**Conditions**: Prerequisites for component are unmet.
**Effect**: Installation fails with 'missing_processing_prerequisite'.

### Rule: Runtime Prerequisite
Install_runtime must be executed before any required_output installation.

submit_installation is only valid when the required_output is in available_outputs and no further components are needed.
