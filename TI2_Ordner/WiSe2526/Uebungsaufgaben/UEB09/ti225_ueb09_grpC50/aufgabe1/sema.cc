#include <stdexcept>

#include "sema.hh"

namespace TI2 {

Sema::Sema(unsigned int counter) : cnt(counter) {
}

void Sema::P(void) {
  std::unique_lock<std::mutex> lock(m);
  while (!cnt) {
    cond.wait(lock);
  }
  cnt--;
}

void Sema::V(void) {
  std::unique_lock<std::mutex> lock(m);
  if (cnt == std::numeric_limits<decltype(cnt)>::max())
    throw std::overflow_error("Cannot increase Semaphore counter");
  cnt++;
  cond.notify_one();
}

} /* namespace TI2 */
