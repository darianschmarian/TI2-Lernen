#ifndef ZUTATENGENERATOR_HH
#define ZUTATENGENERATOR_HH
#include <iostream>
#include <utility>
#include <queue>

class ZutatenGenerator {
public:
  enum TI2_ZUTATEN { CHIA = 0, GOJIBEEREN, PAPAYA };

  /**
   * Returns any zutaten. */
  TI2_ZUTATEN getAnyZutaten();

  /**
   * Returns the next zutaten which is guaranteed to be different from the
   * specified zutaten.
   * */
  TI2_ZUTATEN getOtherZutaten(TI2_ZUTATEN zutaten);
};

std::ostream &operator<<(std::ostream &, ZutatenGenerator::TI2_ZUTATEN);

#endif // ZUTATENGENERATOR_HH
