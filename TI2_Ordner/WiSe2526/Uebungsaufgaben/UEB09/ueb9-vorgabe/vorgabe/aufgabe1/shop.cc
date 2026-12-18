#include <iostream>
#include <thread>
#include <set>

#include "sema.hh"
#include "zutatengenerator.hh"

typedef std::set<ZutatenGenerator::TI2_ZUTATEN> Storage;
Storage storage;

using namespace std::chrono_literals;
static const auto COOKING_TIME = 50ms;

void
herstellung(ZutatenGenerator::TI2_ZUTATEN zutat1,
    ZutatenGenerator::TI2_ZUTATEN zutat2,
    const std::string &gericht) {

  /* hier muesste eure Implementierung stehen:
   * Lager betreten
   * Kisten prüfen
   * ggf. Kisten entnehmen */
  /* Mahlzeit zubereiten */
  std::this_thread::sleep_for(COOKING_TIME);
  std::cout << gericht << " fertiggestellt" << std::endl;

}

void
Raj() {
  ZutatenGenerator cGen;
  Storage::size_type count;

  /* ab hier muesstet ihr eventuell Ergaenzungen vornehmen */
  
  for (int i = 0; i < 1000; i++) {
    count = storage.size();

    switch (count) {
    case 0: { /* empty */
      Storage::value_type zutaten = cGen.getAnyZutaten();
      std::cout << "Raj: fetch " << zutaten << std::endl;
      storage.insert(zutaten);
      break;
    }
    case 1: { /* one element */
      Storage::value_type zutaten;
      ZutatenGenerator::TI2_ZUTATEN other_zutaten;
      
      zutaten = *storage.begin();
      other_zutaten = cGen.getOtherZutaten(zutaten);
      std::cout << "Raj: fetch " << other_zutaten << std::endl;
      storage.insert(other_zutaten);
      
      break;
    }
    default:
      ;
    }
  }
}

/* Ab hier sind keine Aenderungen noetig */

int main() {
    
  std::thread raj(Raj);
  std::thread charlene(herstellung, ZutatenGenerator::PAPAYA, ZutatenGenerator::GOJIBEEREN, "Goji-Glück");
  std::thread simon(herstellung, ZutatenGenerator::CHIA, ZutatenGenerator::PAPAYA, "Papaya-Paradies");
  std::thread theda(herstellung, ZutatenGenerator::CHIA, ZutatenGenerator::GOJIBEEREN, "Chia-Champion");


  raj.join();
  charlene.join();
  simon.join();
  theda.join();

  return EXIT_SUCCESS;
}
