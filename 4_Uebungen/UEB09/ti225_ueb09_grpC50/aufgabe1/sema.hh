#ifndef TI2_SEMA_HH
#define TI2_SEMA_HH 1

#include <mutex>
#include <condition_variable>

namespace TI2 {

class Sema {
public:
  Sema(unsigned int counter = 0);

  /** Decreases the internal counter, blocks on 0. */
  void P(void);

  /** Increases the internal counter. May throw an exception in case
   * of overflow. */
  void V(void);
private:
  unsigned int cnt;
  std::mutex m;
  std::condition_variable cond;
};

} /* namespace TI2 */

#endif /* TI2_SEMA_HH */
