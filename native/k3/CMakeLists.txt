cmake_minimum_required(VERSION 3.16)

project(KaskadK3Native VERSION 0.1.0 LANGUAGES C)

include("${CMAKE_CURRENT_LIST_DIR}/../cmake/KaskadWarnings.cmake")

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)

include(CTest)

add_library(kaskad_k3_native STATIC
    src/k3.c
    include/kaskad/k3.h
)
target_include_directories(kaskad_k3_native PUBLIC
    \${CMAKE_CURRENT_SOURCE_DIR}/include
)

kaskad_apply_warnings(kaskad_k3_native STRICT)
kaskad_apply_warnings(kaskad_k3_native STRICT)

if(BUILD_TESTING)
    add_executable(kaskad-k3-native-bench tests/bench_k3.c)
    target_link_libraries(kaskad-k3-native-bench PRIVATE kaskad_k3_native)
    kaskad_apply_warnings(kaskad-k3-native-bench STRICT)
    kaskad_apply_warnings(kaskad-k3-native-bench STRICT)

    add_executable(kaskad-k3-native-tests tests/test_k3.c)
    target_link_libraries(kaskad-k3-native-tests PRIVATE kaskad_k3_native)
    kaskad_apply_warnings(kaskad-k3-native-tests)
    kaskad_apply_warnings(kaskad-k3-native-tests TEST)
    add_test(NAME kaskad-native-k3-v1 COMMAND kaskad-k3-native-tests)
endif()
