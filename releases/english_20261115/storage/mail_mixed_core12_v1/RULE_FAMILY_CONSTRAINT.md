# Constraints on candidate priority rules

Each email supplies six Boolean facts: (a) a service failure, (b) an impact on the customer's work, (c) no available workaround, (d) an explicit deadline, (e) an executive sender, and (f) an urgent request for action.

- Evaluate three conditions in order. Use the first match, or the default if none match.
- Use each of the six factors once across the three conditions. Each condition has one to three factors.
- A condition may consist of a single factor, two or three factors joined by AND or OR, or two factors joined by AND followed by OR with a third factor. Examples include a, ab, abc, a OR b, a OR b OR c, and ab OR c.
- Adjacent letters indicate AND. AND takes precedence over OR. The rules use no negation, nested parentheses, counts, weights, or numeric thresholds.
- The three matches and the default use P0, P1, P2, and P3 once each. Infer the assignment from the records.
- Each trajectory contains one independent submission. The Boolean fields label_correct and task_success report whether that submission was correct. A false value rules out the submitted label for that case.

These structural constraints are the assumptions behind rule identifiability. They disclose no instance's factor grouping, condition order, or mapping to priority labels. If future experiments include these constraints in model input, disclose them consistently across conditions and record the version. The earlier no-context development calibration omitted these constraints, so its scores belong to a different prompt setting.
