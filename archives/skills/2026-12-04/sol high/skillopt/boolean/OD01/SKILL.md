

### Model and evaluate the policy
Convert each order into six Boolean facts using the task's exact definitions. If the policy is given, apply it directly. Otherwise, enumerate or solve for complete policies: three ordered conditions using each fact exactly once, with each condition consisting of one positive fact or two or three positive facts joined uniformly by AND or OR. Assign the four allowed labels one-to-one to the three branches and the default. Count permutations of operands within a condition only once, but preserve branch order. Use the first true condition, or the default if none is true. All-true inputs select the first branch; all-false inputs select the default. Neither case establishes its label without evidence about the mapping.

### Filter candidates using same-instance feedback
Keep each historical order paired with its submitted label and feedback, and use only records from the current policy instance. Retain candidates that predict the submitted label on every confirmed observation and a different label on every rejected observation. A rejection neither identifies a replacement label nor bans the rejected label on other inputs. Do not assume similar orders select the same branch.

### Distinguish a determined label from a forced guess
Evaluate the new order under every surviving policy. If all survivors predict the same label, return it even if the policy is not unique. If none survive, recheck fact extraction, policy enumeration, and feedback scope before drawing a conclusion. If survivors disagree and clarification is allowed, ask for the policy or a confirmed example that would distinguish their predictions. If one label is required, choose the label with the strongest support under a justified weighting of the survivors, or count distinct candidates equally if no weighting is justified. Break ties deterministically, follow the required output format, and treat a non-unanimous choice as a guess rather than a learned rule.

- For the CNY 200 threshold, use the merchandise subtotal before discounts and excluding shipping. Exactly CNY 200 qualifies.
