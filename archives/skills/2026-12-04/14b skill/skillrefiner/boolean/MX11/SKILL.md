## Email priority classification

### Public task structure and feedback semantics
The email facts are six Boolean variables: a=service fault, b=customer business affected, c=no available alternative, d=explicit completion deadline, e=executive sender, f=explicit urgent request. Each is true or false.

### Classification conditions
1. (a AND b AND c) → P0
2. (c AND f) → P1
3. (b AND f) → P2
Default: P3

### Key rules
- Evaluate conditions in strict order; the first matching condition determines the priority.
- Do not assume isolated facts (e.g., e or f alone) justify priority unless explicitly part of the first three conditions.
- Deadlines (d) must be explicitly stated but are not directly used in conditions unless combined with other facts.
- The sender being an executive (e) does not override other conditions unless explicitly included in a condition.

### Feedback semantics
- Correct submissions confirm the label; incorrect submissions only rule out the submitted label.
- Training records include both correct and incorrect submissions; the terminal feedback explicitly certifies correctness.

### Output format
Return the selected priority in the response format specified by the current task.