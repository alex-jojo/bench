# P04 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g3] B[g2] C[g3] D[g1] E[g3] F[g2] G[g1] H[g2] I[g1]

## H01

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click G gives 001010011.
- 001010011 click D gives 001110011.
- 001110011 click I gives 001110010.
- 001110010 click A gives 101110010.

Terminal reward 1.

## H02

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click A gives 101010111.
- 101010111 click G gives 101010011.
- 101010011 click I gives 101010010.
- 101010010 click D gives 101110010.

Terminal reward 1.

## H03

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click G gives 001010011.
- 001010011 click E gives 001100011.
- 001100011 click D gives 001000011.
- 001000011 click A gives 101000011.
- 101000011 click I gives 101000010.
- 101000010 click E gives 101110010.

Terminal reward 1.

## H04

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click I gives 001010110.
- 001010110 click A gives 101010110.
- 101010110 click I gives 101010111.
- 101010111 click D gives 101110111.
- 101110111 click I gives 101110110.
- 101110110 click G gives 101110010.

Terminal reward 1.

## H05

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click A gives 101010111.
- 101010111 click H gives 101010100.
- 101010100 click D gives 101110100.
- 101110100 click H gives 101110111.
- 101110111 click E gives 101000111.
- 101000111 click G gives 101000011.
- 101000011 click I gives 101000010.
- 101000010 click E gives 101110010.

Terminal reward 1.

## H06

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click A gives 101010111.
- 101010111 click I gives 101010110.
- 101010110 click D gives 101110110.
- 101110110 click G gives 101110010.

Terminal reward 1.

## H07

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click A gives 101010111.
- 101010111 click I gives 101010110.
- 101010110 click G gives 101010010.
- 101010010 click D gives 101110010.

Terminal reward 1.

## H08

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click G gives 001010011.
- 001010011 click H gives 001010000.
- 001010000 click A gives 101010000.
- 101010000 click D gives 101110000.
- 101110000 click I gives 101110001.
- 101110001 click H gives 101110010.

Terminal reward 1.

## H09

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click I gives 001010110.
- 001010110 click H gives 001010101.
- 001010101 click A gives 101010101.
- 101010101 click H gives 101010110.
- 101010110 click D gives 101110110.
- 101110110 click G gives 101110010.

Terminal reward 1.

## H10

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click I gives 001010110.
- 001010110 click G gives 001010010.
- 001010010 click I gives 001010011.
- 001010011 click D gives 001110011.
- 001110011 click I gives 001110010.
- 001110010 click E gives 001000010.
- 001000010 click A gives 101000010.
- 101000010 click E gives 101110010.

Terminal reward 1.

## H11

Start 001010111. Goal 101110010. Budget 4.

- 001010111 click G gives 001010011.
- 001010011 click H gives 001010000.
- 001010000 click F gives 001011000.
- 001011000 click D gives 001111000.

Terminal reward 0.

## H12

Start 001010111. Goal 101110010. Budget 5.

- 001010111 click G gives 001010011.
- 001010011 click E gives 001100011.
- 001100011 click D gives 001000011.
- 001000011 click A gives 101000011.
- 101000011 click G gives 101000111.

Terminal reward 0.

## H13

Start 001010111. Goal 101110010. Budget 6.

- 001010111 click G gives 001010011.
- 001010011 click F gives 001011011.
- 001011011 click E gives 001101011.
- 001101011 click H gives 001101000.
- 001101000 click D gives 001001000.
- 001001000 click F gives 001000000.

Terminal reward 0.

## H14

Start 001010111. Goal 101110010. Budget 7.

- 001010111 click A gives 101010111.
- 101010111 click H gives 101010100.
- 101010100 click C gives 110010100.
- 110010100 click D gives 110110100.
- 110110100 click I gives 110110101.
- 110110101 click A gives 010110101.
- 010110101 click B gives 001110101.

Terminal reward 0.

## H15

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click G gives 001010011.
- 001010011 click H gives 001010000.
- 001010000 click B gives 010010000.
- 010010000 click G gives 010010100.
- 010010100 click A gives 110010100.
- 110010100 click B gives 101010100.
- 101010100 click I gives 101010101.
- 101010101 click E gives 101100101.

Terminal reward 0.

## H16

Start 001010111. Goal 101110010. Budget 4.

- 001010111 click I gives 001010110.
- 001010110 click C gives 010010110.
- 010010110 click F gives 010011110.
- 010011110 click E gives 010101110.

Terminal reward 0.

## H17

Start 001010111. Goal 101110010. Budget 5.

- 001010111 click I gives 001010110.
- 001010110 click H gives 001010101.
- 001010101 click E gives 001100101.
- 001100101 click F gives 001101101.
- 001101101 click D gives 001001101.

Terminal reward 0.

## H18

Start 001010111. Goal 101110010. Budget 6.

- 001010111 click I gives 001010110.
- 001010110 click C gives 010010110.
- 010010110 click F gives 010011110.
- 010011110 click G gives 010011010.
- 010011010 click H gives 010011001.
- 010011001 click C gives 001011001.

Terminal reward 0.

## H19

Start 001010111. Goal 101110010. Budget 7.

- 001010111 click I gives 001010110.
- 001010110 click A gives 101010110.
- 101010110 click H gives 101010101.
- 101010101 click I gives 101010100.
- 101010100 click H gives 101010111.
- 101010111 click C gives 110010111.
- 110010111 click G gives 110010011.

Terminal reward 0.

## H20

Start 001010111. Goal 101110010. Budget 8.

- 001010111 click G gives 001010011.
- 001010011 click H gives 001010000.
- 001010000 click A gives 101010000.
- 101010000 click D gives 101110000.
- 101110000 click G gives 101110100.
- 101110100 click A gives 001110100.
- 001110100 click C gives 010110100.
- 010110100 click D gives 010010100.

Terminal reward 0.
