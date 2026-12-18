/* Sum the 32 established coordinates over a supplied affine flat.
   Compile alongside the unchanged scalar implementation. */
#include <stdint.h>
#include <string.h>
#include "krakken.h"

uint32_t degree_coefficient(const uint64_t base[32], const uint64_t *directions,
                            unsigned dimension, int rounds) {
    uint64_t current[32], total[32] = {0};
    memcpy(current, base, sizeof current);
    for (unsigned j = 0; j < (1u << dimension); ++j) {
        if (j) {
            unsigned bit = __builtin_ctz(j);
            for (unsigned i = 0; i < 32; ++i)
                current[i] ^= directions[32 * bit + i];
        }
        uint64_t state[32];
        memcpy(state, current, sizeof state);
        krakken_permute_scalar_rounds(state, rounds);
        for (unsigned i = 0; i < 32; ++i) total[i] ^= state[i];
    }
    static const unsigned bitpos[] = {11,18,11,30};
    uint32_t result = 0;
    for (unsigned i = 0; i < 32; ++i)
        result |= (uint32_t)((total[(7*i)%32] >> bitpos[i%4]) & 1) << i;
    return result;
}
