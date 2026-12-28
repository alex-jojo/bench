

## Installation Prerequisite Rule
If installing component X requires prerequisite Y, then Y must be installed before X can be installed. Failure to meet this condition results in irreversible failure and ends the work order.

**Conditions**: 
- Component X is the target of installation
- Prerequisite Y is a required output for X's installation
- Y is not already installed

**Effect**: 
- Installation of X is voided
- Work order ends immediately
- No work units are consumed

The PDF component requires the Layout component to be installed before installation. Missing Layout leads to invalid installation.

The Preview component requires the Layout component to be installed before installation. Missing Layout leads to invalid installation.

The Screen component requires the Layout component to be installed before installation. Missing Layout leads to invalid installation.
