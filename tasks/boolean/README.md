# Boolean rule classification

For each complete observation, submit one of the four labels allowed by the instance. Each instance has 20 public historical submissions and 12 held-out cases. The [family guide](suite/README.md) covers the common Boolean definitions and native CLIs.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Email priority](email-priority/README.md) | MX01–MX12 | [MX01](../../storage/balanced_mail_order_en_v1/mail/instances/MX01/training20/trajectories.jsonl) | [MX01](../../storage/balanced_mail_order_en_v1/mail/instances/MX01/test12/public/questions.jsonl) | [Protocol](../../experiments/skill_experiments/bool_protocol.py) · [Grader](../../experiments/skill_experiments/adapters.py) |
| [Checkout promotions](checkout-promotions/README.md) | OD01–OD12 | [OD01](../../storage/balanced_mail_order_en_v1/order/instances/OD01/training20/trajectories.jsonl) | [OD01](../../storage/balanced_mail_order_en_v1/order/instances/OD01/public/test12.jsonl) | [Protocol](../../experiments/skill_experiments/bool_protocol.py) · [Grader](checkout-promotions/source/environment.py) |
| [Code review routing](code-review-routing/README.md) | CO01–CO12 | [CO01](code-review-routing/source/data12_balanced/CO01/public/training20.jsonl) | [CO01](code-review-routing/source/data12_balanced/CO01/public/test12.jsonl) | [Protocol](../../experiments/skill_experiments/bool_protocol.py) · [Grader](code-review-routing/source/episode.py) |
| [Hotel booking](hotel-booking/README.md) | HT01–HT12 | [By company](hotel-booking/source/historical_references.json) | [HT01](hotel-booking/source/public/en/HT01/test12.jsonl) | [Protocol](../../experiments/skill_experiments/bool_protocol.py) · [Grader](hotel-booking/source/__init__.py) |

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.

[Predict Cross v2 + L2 No Replay](../../algorithm/skillstate/README.md#boolean-classification)
learns one ordered decision list per instance from the twenty public submissions.
