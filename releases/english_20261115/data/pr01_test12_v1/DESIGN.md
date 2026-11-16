# PR01 test12 作者设计

固定规则与工具预算不变；12种适用集合各一题，6通过、6需补正。所有名称和材料为合成。

这是测试数据构造，不含学习轨迹。实际推理结果独立保存，不按结果换题。

| ID | 结算 | 数据 | 现场 | 等级 | 适用项 | 适用项问题 | 不适用项问题 |
|---|---|---|---|---|---|---|---|
| Q01 | domestic/direct | none | False | standard | AB | A | 无 |
| Q02 | domestic/direct | anonymous | True | premium | ABF | 无 | E,X |
| Q03 | domestic/platform | personal | False | premium | ABE | 无 | D |
| Q04 | domestic/platform | personal | True | standard | ABEF | E | 无 |
| Q05 | overseas/direct | none | False | standard | ABC | 无 | D,Y |
| Q06 | overseas/direct | anonymous | True | premium | ABCF | F | 无 |
| Q07 | overseas/direct | personal | False | premium | ABCE | C | 无 |
| Q08 | overseas/direct | personal | True | standard | ABCEF | 无 | D,X |
| Q09 | overseas/platform | none | False | standard | ABD | D | 无 |
| Q10 | overseas/platform | anonymous | True | premium | ABDF | 无 | C,E |
| Q11 | overseas/platform | personal | False | premium | ABDE | 无 | F,Y |
| Q12 | overseas/platform | personal | True | standard | ABDEF | B | 无 |
