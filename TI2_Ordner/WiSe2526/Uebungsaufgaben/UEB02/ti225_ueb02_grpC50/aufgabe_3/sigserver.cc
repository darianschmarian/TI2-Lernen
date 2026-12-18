#include <iostream>
#include <csignal>
#include <unistd.h>

/*
   Funktion: signal_handler
   Zweck:
     - Verarbeitet das empfangene Signal SIGCONT.
     - Gibt Signalnummer, PID und UID des sendenden Prozesses aus.

   Parameter:
     - sig:       Signalnummer (z. B. 19 für SIGCONT)
     - info:      Zeiger auf siginfo_t-Struktur mit Zusatzinformationen
                  (z. B. PID, UID des sendenden Prozesses)
     - context:   Zeiger auf den aktuellen Kontext (wird hier nicht verwendet)

   Vorbedingung:
     - Der Handler muss mit SA_SIGINFO registriert sein, damit siginfo_t gültig ist.

   Nachbedingung:
     - Signalnummer, Sender-PID und -UID werden auf die Standardausgabe geschrieben.
*/
void signal_handler(int sig, siginfo_t* info, void* context) {
  std::cout << "Signal empfangen: " << sig << std::endl;
  std::cout << "Gesendet von PID: " << info->si_pid
            << " (UID: " << info->si_uid << ")" << std::endl;
}

/*
   Funktion: main
   Zweck:
     - Initialisiert den Signal-Handler für SIGCONT.
     - Wartet anschließend unendlich auf eingehende Signale.

   Ablauf:
     1. sigaction-Struktur anlegen und initialisieren.
     2. Signal-Handler (signal_handler) registrieren.
     3. Prozess-ID ausgeben.
     4. Mit pause() auf Signale warten.

   Rückgabewert:
     - 0 bei erfolgreicher Ausführung.
     - 1, wenn sigaction fehlschlägt.

*/
int main() {
  struct sigaction sa{};                  // Struktur für Signalbehandlung
  sa.sa_sigaction = signal_handler;       // Handler-Funktion zuweisen
  sa.sa_flags = SA_SIGINFO;               // erweiterte Signalinfo aktivieren
  sigemptyset(&sa.sa_mask);               // keine weiteren blockierten Signale

  // Signal-Handler für SIGCONT installieren
  if (sigaction(SIGCONT, &sa, nullptr) == -1) {
    perror("sigaction");                  // Fehlermeldung ausgeben
    return 1;
  }

  // Ausgabe der Prozess-ID zur Identifikation
  std::cout << "sigserver läuft (PID: " << getpid()
            << ") – wartet auf SIGCONT..." << std::endl;

  // Endlosschleife: Prozess wartet auf Signale
  while (true) {
    pause();  // Prozess schläft, bis Signal empfangen wird
  }
  return 0;   // (wird nie erreicht)
}