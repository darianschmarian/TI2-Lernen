#include <chrono>
#include <functional>
#include <iostream>
#include <random>

#include "zutatengenerator.hh"

auto seed = std::chrono::high_resolution_clock::now().time_since_epoch().count();
auto prng = std::bind(std::uniform_int_distribution<int>(0,2),
                      std::mt19937(seed));

ZutatenGenerator::TI2_ZUTATEN
ZutatenGenerator::getAnyZutaten() {
  return static_cast<TI2_ZUTATEN>(prng());
}

ZutatenGenerator::TI2_ZUTATEN
ZutatenGenerator::getOtherZutaten(ZutatenGenerator::TI2_ZUTATEN zutaten) {
  int nextNumber;
      
  do {
    nextNumber = prng();
  } while ((TI2_ZUTATEN)nextNumber == zutaten);

  return (TI2_ZUTATEN)nextNumber;
}

std::ostream &
operator<<(std::ostream &os, ZutatenGenerator::TI2_ZUTATEN zutaten) {
  switch(zutaten) {
  case ZutatenGenerator::CHIA:
    os << "Chia";
    break;
  case ZutatenGenerator::GOJIBEEREN:
    os << "Gojibeeren";
    break;
  case ZutatenGenerator::PAPAYA:
    os << "Papaya";
    break;
  default:
    os << "(unbekannte Zutat)";    
  }

  return os;
}

