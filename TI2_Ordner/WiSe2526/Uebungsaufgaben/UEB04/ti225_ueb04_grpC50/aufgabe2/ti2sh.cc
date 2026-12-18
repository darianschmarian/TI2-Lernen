#include <cstddef>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>

#include <iostream>
#include <memory>
#include <vector>

#include "shell.hh"
#include "sighnd.hh"

using namespace std;
using namespace ti2;

/*
 * make_argv – Umwandlung einer Argumentliste
 *
 * Beschreibung:
 *   Wandelt einen std::vector<std::string> in ein für execv()
 *   notwendiges NULL-terminiertes Array aus char*-Zeigern um.
 *
 * Vorbedingungen:
 *   - Der Vektor enthält gültige Strings.
 *
 * Nachbedingungen:
 *   - Rückgabe ist ein vector<char*> mit nullptr als letztem Eintrag.
 */
std::vector<char*> make_argv(const std::vector<std::string>& args) {
    std::vector<char*> result;
    result.reserve(args.size() + 1);

    for (const auto& s : args) {
        result.push_back(const_cast<char*>(s.c_str()));
    }

    result.push_back(nullptr);
    return result;
}

int main() {
    /* Registrieren des SIGCHLD-Handlers */
    SignalHandler::install();

    while (true) {
        auto [path, cmd] = Shell::readCommand();

        if (!cmd)
            continue;

        /*
         * Ausführung des Kommandos
         *
         * Vorgehen:
         * 1. Kindprozess durch fork() erzeugen.
         * 2. Im Kindprozess execv() aufrufen.
         * 3. Im Elternprozess abhängig vom Modus warten oder fortfahren.
         */

        pid_t pid = fork();

        if (pid < 0) {
            /* Fehlerfall */
            perror("fork");
            continue;
        }

        else if (pid == 0) {
            /*
             * Kindprozess – Ausführung des Programms
             *
             * Beschreibung:
             *   Führt execv() aus und ersetzt damit den aktuellen Prozess.
             *
             * Ablauf:
             *   1. Argumente in char*-Array konvertieren.
             *   2. execv() aufrufen.
             *   3. Bei Fehler: Meldung und Prozess beenden.
             */
            auto argv_c = make_argv(cmd->argv);
            execv(path.c_str(), argv_c.data());

            perror("execv");
            _exit(1);
        }

        else {
            /*
             * Elternprozess – Kontrolle des Prozessablaufs
             *
             * Ablauf:
             *   1. Hintergrundprozess: nicht warten.
             *   2. Vordergrundprozess: auf Ende warten.
             */
            if (!cmd->background) {
                SignalHandler::block(pid);
            }
        }
    }

    return 0;
}