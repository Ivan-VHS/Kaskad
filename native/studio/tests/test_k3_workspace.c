#ifdef NDEBUG
#undef NDEBUG
#endif

#include "kaskad_studio/k3_workspace.h"

#include <assert.h>
#include <stdio.h>
#include <string.h>

static void expect_result(const char *left, const char *right,
                          k3_studio_operation operation, const char *expected)
{
    char output[64];
    k3_error error;
    assert(kaskad_studio_k3_calculate(left, right, operation,
                                      output, sizeof output, &error) == K3_OK);
    assert(strcmp(output, expected) == 0);
}

int main(void)
{
    char output[64];
    char short_output[3] = {'X', 'X', 'X'};
    k3_error error;

    expect_result("1k", "1", K3_STUDIO_ADD, "1k1");
    expect_result("1k", "1", K3_STUDIO_SUBTRACT, "999");
    expect_result("1k", "1k", K3_STUDIO_MULTIPLY, "1k0k");
    expect_result("50k0k1", "1", K3_STUDIO_COMPARE, "GREATER");
    expect_result("1", "1", K3_STUDIO_COMPARE, "EQUAL");
    expect_result("1", "1k", K3_STUDIO_COMPARE, "LESS");

    assert(kaskad_studio_k3_calculate("01", "1", K3_STUDIO_ADD,
                                      output, sizeof output, &error) == K3_INVALID_SYNTAX);
    assert(output[0] == '\0');

    assert(kaskad_studio_k3_calculate("1k", "1", K3_STUDIO_ADD,
                                      short_output, sizeof short_output, &error) ==
           K3_BUFFER_TOO_SMALL);
    assert(short_output[0] == '\0');

    puts("Kaskad Studio K3 workspace tests: PASS");
    return 0;
}
