#include <iostream>
#include <thread>
#include <set>

#include "sema.hh"
#include "zutatengenerator.hh"

typedef std::set<ZutatenGenerator::TI2_ZUTATEN> Storage;
Storage storage;

using namespace std::chrono_literals;
static const auto COOKING_TIME = 50ms;

/* Semaphoren:
 * - mutexS: exklusiver Zugriff auf storage & Status
 * - emptyS: Lager ist leer -> Raj darf liefern
 * - cookPG/cookCP/cookCG: Raj weckt gezielt den passenden Koch
 */
static TI2::Sema mutexS(1);
static TI2::Sema emptyS(1);

static TI2::Sema cookPG(0); // PAPAYA + GOJIBEEREN -> "Goji-Glück"
static TI2::Sema cookCP(0); // CHIA + PAPAYA      -> "Papaya-Paradies"
static TI2::Sema cookCG(0); // CHIA + GOJIBEEREN  -> "Chia-Champion"

static bool donePG = false;
static bool doneCP = false;
static bool doneCG = false;

static bool isPair(ZutatenGenerator::TI2_ZUTATEN a,
                   ZutatenGenerator::TI2_ZUTATEN b,
                   ZutatenGenerator::TI2_ZUTATEN x,
                   ZutatenGenerator::TI2_ZUTATEN y)
{
  return (a == x && b == y) || (a == y && b == x);
}

enum Dish { PG, CP, CG };

static Dish dishFor(ZutatenGenerator::TI2_ZUTATEN a, ZutatenGenerator::TI2_ZUTATEN b)
{
  if (isPair(a, b, ZutatenGenerator::PAPAYA, ZutatenGenerator::GOJIBEEREN)) return PG;
  if (isPair(a, b, ZutatenGenerator::CHIA,   ZutatenGenerator::PAPAYA))     return CP;
  return CG; // CHIA + GOJIBEEREN
}

static bool dishOpen(Dish d)
{
  if (d == PG) return !donePG;
  if (d == CP) return !doneCP;
  return !doneCG;
}

void
herstellung(ZutatenGenerator::TI2_ZUTATEN zutat1,
            ZutatenGenerator::TI2_ZUTATEN zutat2,
            const std::string &gericht)
{
  Dish myDish = dishFor(zutat1, zutat2);

  /* auf "eigene" Lieferung warten */
  if (myDish == PG) cookPG.P();
  else if (myDish == CP) cookCP.P();
  else cookCG.P();

  /* Lager betreten & Zutaten entnehmen */
  mutexS.P();
  storage.erase(zutat1);
  storage.erase(zutat2);

  if (myDish == PG) donePG = true;
  else if (myDish == CP) doneCP = true;
  else doneCG = true;

  mutexS.V();

  /* Lager ist wieder leer -> Raj darf neu liefern */
  emptyS.V();

  /* Mahlzeit zubereiten */
  std::this_thread::sleep_for(COOKING_TIME);
  std::cout << gericht << " fertiggestellt" << std::endl;
}

void
Raj()
{
  ZutatenGenerator cGen;

  while (true) {
    /* Abbruch, wenn alles fertig */
    mutexS.P();
    bool allDone = donePG && doneCP && doneCG;
    mutexS.V();
    if (allDone) break;

    /* warten bis Lager leer ist */
    emptyS.P();

    /* nach dem Aufwachen erneut prüfen */
    mutexS.P();
    allDone = donePG && doneCP && doneCP && doneCG;
    mutexS.V();
    if (allDone) { emptyS.V(); break; }

    /* so lange ziehen, bis ein noch offenes Gericht getroffen wird */
    ZutatenGenerator::TI2_ZUTATEN z1, z2;
    Dish d;

    while (true) {
      z1 = cGen.getAnyZutaten();
      z2 = cGen.getOtherZutaten(z1);
      d = dishFor(z1, z2);

      mutexS.P();
      bool open = dishOpen(d);
      mutexS.V();

      if (open) break;
    }

    /* einlagern */
    mutexS.P();
    storage.clear();
    std::cout << "Raj: fetch " << z1 << std::endl;
    storage.insert(z1);
    std::cout << "Raj: fetch " << z2 << std::endl;
    storage.insert(z2);
    mutexS.V();

    /* passenden Koch wecken */
    if (d == PG) cookPG.V();
    else if (d == CP) cookCP.V();
    else cookCG.V();
  }
}

/* Ab hier sind keine Aenderungen noetig */

int main()
{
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