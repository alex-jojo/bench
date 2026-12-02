

## Validate Field Values
Cross-check all written field values against the reference data. Ensure dates, names, and other fields match exactly as provided in the work order.

## Conditional Sections
Add section c (cohort training) when cohort_training is true. Add section d (handover details) when cross_city_move is true. Add section e (relocation support) when support_requested is true. Add section f (access slot) when normally_remote is true.

## Core Sections
Always include sections a and b first as they contain essential employee information (position/start date and contact details).

## Prevent Duplicate Sections
Always check if a section ID already exists in the draft before writing. If present, skip writing to avoid duplicates.
