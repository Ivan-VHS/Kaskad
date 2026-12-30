cmake_minimum_required(VERSION 3.16)

project(KaskadPredicateNative VERSION 0.1.0 LANGUAGES C)

include("${CMAKE_CURRENT_LIST_DIR}/../cmake/KaskadWarnings.cmake")

set(CMAKE_C_STANDARD 17)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)

include(CTest)

add_library(kaskad_predicate_native STATIC
    src/predicate_graph.c
    include/kaskad_predicate/predicate_graph.h
)
target_include_directories(kaskad_predicate_native PUBLIC
    \${CMAKE_CURRENT_SOURCE_DIR}/include
)
set_target_properties(kaskad_predicate_native PROPERTIES
    C_STANDARD 17
    C_STANDARD_REQUIRED ON
    C_EXTENSIONS OFF
)

kaskad_apply_warnings(kaskad_predicate_native STRICT)
kaskad_apply_warnings(kaskad_predicate_native STRICT)

if(BUILD_TESTING)
    add_executable(kaskad-predicate-native-tests tests/test_predicate_graph.c)
    target_link_libraries(kaskad-predicate-native-tests PRIVATE kaskad_predicate_native)
    kaskad_apply_warnings(kaskad-predicate-native-tests)
    kaskad_apply_warnings(kaskad-predicate-native-tests TEST)
    add_test(NAME kaskad-native-predicate-graph-v1 COMMAND kaskad-predicate-native-tests)
endif()
