#include <thread>
#include <iostream>
#include <chrono>
#include <mutex>

using namespace std;

int nr_threads = 5;
unsigned int zaehler = 0; 
mutex m; // Mutex anlegen 

void zaehlen () { 


  unsigned int countdown=20;
  while (countdown>0) {

    countdown--;
    unsigned int tmp;

    unique_lock<mutex> lock(m); // Diesen Aufruf an den Beginn des

		tmp=zaehler;
    tmp++;
    zaehler=tmp;

    cout << tmp;  // Ausgabe von tmp
    cout << endl; // Ausgabe Zeilenumbruch

    lock.unlock(); // Diesen Aufruf ans Ende des kritischen Abschnitts
		   // schreiben.

    double one=2342244545634223423423423423423.899342342344345;
    double two=0;
    // in dieser for-Schleife findet eine aufwendige Berechnung statt,
    for (volatile unsigned int i=0; i < 5000; i++) {
      one=one/2.4549545; 
      two=one*1.34932; 
      two=two+1;
    }

    std::this_thread::sleep_for(1s); // 1 s schlafen
  }
}

int main() {
  thread faeden[nr_threads];
  while (nr_threads>0) {
    nr_threads--;
    faeden[nr_threads]= thread(zaehlen);
  }
  while (nr_threads<5) {
    faeden[nr_threads].join();
    nr_threads++;
  }
}