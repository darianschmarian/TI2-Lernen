#include <cstddef>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>

#include <iostream>
#include <memory>

#include "shell.hh"
#include "sighnd.hh"

using namespace std;
using namespace ti2;

int main(){
  /* Registrieren des Signalhandlers */
  SignalHandler::install();

  while (true) {
    auto [path, cmd] = Shell::readCommand();

    if (!cmd)
      continue;

    /* Hier muesste die Ausfuehrung stehen */
    pid_t pid = -1;

    /* fork */
    /* im Kindprozess execv(path, cmd) aufrufen  */

    /* Im Elternprozess SignalHandler::block(pid) aufrufen, wenn
     * der Kindprozess nicht im Hintergrund ist. Der Elternprozess
     * wird dadurch blockiert, bis sich der Kindprozess beendet. */

  }
    
  return 0;
}
