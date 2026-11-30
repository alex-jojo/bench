# P03 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g1] C[g2] D[g3] E[g3] F[g2] G[g3] H[g1] I[g1]

## H01

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click F gives 001110101.
- 001110101 click C gives 010110101.
- 010110101 click E gives 010100101.
- 010100101 click D gives 010000101.

Terminal reward 1.

## H02

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click C gives 001101101.
- 001101101 click D gives 001001101.
- 001001101 click E gives 001011101.
- 001011101 click B gives 011011101.
- 011011101 click F gives 010000101.

Terminal reward 1.

## H03

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click E gives 000111101.
- 000111101 click G gives 000111001.
- 000111001 click D gives 000011001.
- 000011001 click F gives 001000001.
- 001000001 click G gives 001000101.
- 001000101 click C gives 010000101.

Terminal reward 1.

## H04

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click G gives 000101001.
- 000101001 click D gives 000001001.
- 000001001 click G gives 000001101.
- 000001101 click F gives 001010101.
- 001010101 click E gives 001000101.
- 001000101 click C gives 010000101.

Terminal reward 1.

## H05

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click B gives 010101101.
- 010101101 click D gives 010001101.
- 010001101 click I gives 010001100.
- 010001100 click B gives 001011100.
- 001011100 click B gives 011011100.
- 011011100 click I gives 011011101.
- 011011101 click F gives 010000101.

Terminal reward 1.

## H06

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click E gives 000111101.
- 000111101 click F gives 001100101.
- 001100101 click C gives 010100101.
- 010100101 click D gives 010000101.

Terminal reward 1.

## H07

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click F gives 001110101.
- 001110101 click F gives 001111101.
- 001111101 click B gives 011111101.
- 011111101 click F gives 010100101.
- 010100101 click D gives 010000101.

Terminal reward 1.

## H08

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click E gives 000111101.
- 000111101 click F gives 001100101.
- 001100101 click G gives 001100001.
- 001100001 click C gives 010100001.
- 010100001 click D gives 010000001.
- 010000001 click G gives 010000101.

Terminal reward 1.

## H09

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click F gives 001110101.
- 001110101 click F gives 001111101.
- 001111101 click E gives 001101101.
- 001101101 click B gives 011101101.
- 011101101 click E gives 011111101.
- 011111101 click D gives 011011101.
- 011011101 click F gives 010000101.

Terminal reward 1.

## H10

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click D gives 000001101.
- 000001101 click B gives 010001101.
- 010001101 click I gives 010001100.
- 010001100 click B gives 001011100.
- 001011100 click B gives 011011100.
- 011011100 click F gives 010000100.
- 010000100 click H gives 010000110.
- 010000110 click H gives 010000101.

Terminal reward 1.

## H11

Start 000101101. Goal 010000101. Budget 4.

- 000101101 click A gives 100101101.
- 100101101 click C gives 101101101.
- 101101101 click A gives 001101101.
- 001101101 click G gives 001101001.

Terminal reward 0.

## H12

Start 000101101. Goal 010000101. Budget 5.

- 000101101 click D gives 000001101.
- 000001101 click I gives 000001100.
- 000001100 click D gives 000101100.
- 000101100 click F gives 001110100.
- 001110100 click C gives 010110100.

Terminal reward 0.

## H13

Start 000101101. Goal 010000101. Budget 6.

- 000101101 click I gives 000101100.
- 000101100 click D gives 000001100.
- 000001100 click I gives 000001101.
- 000001101 click C gives 001001101.
- 001001101 click C gives 010001101.
- 010001101 click I gives 010001100.

Terminal reward 0.

## H14

Start 000101101. Goal 010000101. Budget 7.

- 000101101 click I gives 000101100.
- 000101100 click F gives 001110100.
- 001110100 click I gives 001110101.
- 001110101 click F gives 001111101.
- 001111101 click B gives 011111101.
- 011111101 click D gives 011011101.
- 011011101 click I gives 011011100.

Terminal reward 0.

## H15

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click A gives 100101101.
- 100101101 click C gives 101101101.
- 101101101 click C gives 110101101.
- 110101101 click E gives 110111101.
- 110111101 click H gives 110111111.
- 110111111 click E gives 110101111.
- 110101111 click C gives 111101111.
- 111101111 click C gives 100101111.

Terminal reward 0.

## H16

Start 000101101. Goal 010000101. Budget 4.

- 000101101 click E gives 000111101.
- 000111101 click H gives 000111111.
- 000111111 click C gives 001111111.
- 001111111 click A gives 101111111.

Terminal reward 0.

## H17

Start 000101101. Goal 010000101. Budget 5.

- 000101101 click D gives 000001101.
- 000001101 click G gives 000001001.
- 000001001 click E gives 000011001.
- 000011001 click F gives 001000001.
- 001000001 click G gives 001000101.

Terminal reward 0.

## H18

Start 000101101. Goal 010000101. Budget 6.

- 000101101 click E gives 000111101.
- 000111101 click B gives 010111101.
- 010111101 click I gives 010111100.
- 010111100 click B gives 001101100.
- 001101100 click I gives 001101101.
- 001101101 click B gives 011101101.

Terminal reward 0.

## H19

Start 000101101. Goal 010000101. Budget 7.

- 000101101 click C gives 001101101.
- 001101101 click C gives 010101101.
- 010101101 click E gives 010111101.
- 010111101 click C gives 011111101.
- 011111101 click F gives 010100101.
- 010100101 click B gives 001110101.
- 001110101 click C gives 010110101.

Terminal reward 0.

## H20

Start 000101101. Goal 010000101. Budget 8.

- 000101101 click F gives 001110101.
- 001110101 click I gives 001110100.
- 001110100 click C gives 010110100.
- 010110100 click F gives 010111100.
- 010111100 click I gives 010111101.
- 010111101 click A gives 110111101.
- 110111101 click H gives 110111111.
- 110111111 click C gives 111111111.

Terminal reward 0.
