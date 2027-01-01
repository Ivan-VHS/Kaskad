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
    ${CMAKE_CURRENT_SOURCE_DIR}/include
    ${CMAKE_CURRENT_SOURCE_DIR}/../../../sdk/reaper/include
)

kaskad_apply_warnings(kaskad_k3_native STRICT)

# Reaper C ABI adapter over Kaskad's existing bounded arbitrary-precision K3 core.
set_target_properties(kaskad_k3_native PROPERTIES POSITION_INDEPENDENT_CODE ON)
add_library(kaskad_reaper_provider SHARED src/reaper_provider.c)
target_link_libraries(kaskad_reaper_provider PRIVATE kaskad_k3_native)
target_include_directories(kaskad_reaper_provider PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_compile_definitions(kaskad_reaper_provider PRIVATE KASKAD_REAPER_PROVIDER_BUILD=1)
kaskad_apply_warnings(kaskad_reaper_provider STRICT)


if(BUILD_TESTING)
    add_executable(kaskad-k3-native-bench tests/bench_k3.c)
    target_link_libraries(kaskad-k3-native-bench PRIVATE kaskad_k3_native)
    kaskad_apply_warnings(kaskad-k3-native-bench STRICT)

    add_executable(kaskad-k3-native-tests tests/test_k3.c)
    target_link_libraries(kaskad-k3-native-tests PRIVATE kaskad_k3_native)
    kaskad_apply_warnings(kaskad-k3-native-tests TEST)
    add_test(NAME kaskad-native-k3-v1 COMMAND kaskad-k3-native-tests)

    add_executable(kaskad-reaper-provider-tests tests/test_reaper_provider.c)
    target_link_libraries(kaskad-reaper-provider-tests PRIVATE kaskad_reaper_provider)
    kaskad_apply_warnings(kaskad-reaper-provider-tests TEST)
    add_test(NAME kaskad-reaper-provider-abi-v1 COMMAND kaskad-reaper-provider-tests)
endif()

# Optional Zig checked multiply-add for the arbitrary-precision K3 core.
option(KASKAD_ENABLE_ZIG_NATIVE_ABI "Use Zig checked multiply-add in K3 group accumulation" OFF)
set(KASKAD_ZIG_TARGET "" CACHE STRING "Zig target triple matching the active CMake toolchain (optional)")
if(KASKAD_ENABLE_ZIG_NATIVE_ABI)
    find_program(KASKAD_ZIG_EXECUTABLE NAMES zig)
    if(NOT KASKAD_ZIG_EXECUTABLE)
        message(FATAL_ERROR "KASKAD_ENABLE_ZIG_NATIVE_ABI requires Zig 0.17.1 or newer on PATH")
    endif()
    if(CMAKE_CROSSCOMPILING AND KASKAD_ZIG_TARGET STREQUAL "")
        message(FATAL_ERROR "Set KASKAD_ZIG_TARGET when enabling Zig for a cross-compiled build")
    endif()
    set(KASKAD_ZIG_PREFIX "${CMAKE_CURRENT_BINARY_DIR}/zig-native")
    if(WIN32)
        set(KASKAD_ZIG_ARCHIVE "${KASKAD_ZIG_PREFIX}/lib/ivhs_kaskad_zig.lib")
    else()
        set(KASKAD_ZIG_ARCHIVE "${KASKAD_ZIG_PREFIX}/lib/libivhs_kaskad_zig.a")
    endif()
    set(KASKAD_ZIG_BUILD_ARGUMENTS --prefix "${KASKAD_ZIG_PREFIX}")
    if(NOT KASKAD_ZIG_TARGET STREQUAL "")
        list(APPEND KASKAD_ZIG_BUILD_ARGUMENTS "-Dtarget=${KASKAD_ZIG_TARGET}")
    endif()
    add_custom_command(
        OUTPUT "${KASKAD_ZIG_ARCHIVE}"
        COMMAND "${KASKAD_ZIG_EXECUTABLE}" fmt --check build.zig src/root.zig
        COMMAND "${KASKAD_ZIG_EXECUTABLE}" build test --summary all
        COMMAND "${KASKAD_ZIG_EXECUTABLE}" build ${KASKAD_ZIG_BUILD_ARGUMENTS} --summary all
        WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}/../../zig"
        DEPENDS
            "${CMAKE_CURRENT_SOURCE_DIR}/../../zig/build.zig"
            "${CMAKE_CURRENT_SOURCE_DIR}/../../zig/src/root.zig"
        VERBATIM
    )
    add_custom_target(kaskad_zig_native_abi_build DEPENDS "${KASKAD_ZIG_ARCHIVE}")
    add_library(kaskad_zig_native_abi STATIC IMPORTED GLOBAL)
    set_target_properties(kaskad_zig_native_abi PROPERTIES
        IMPORTED_LOCATION "${KASKAD_ZIG_ARCHIVE}"
        INTERFACE_INCLUDE_DIRECTORIES "${CMAKE_CURRENT_SOURCE_DIR}/../../zig/include"
    )
    add_dependencies(kaskad_k3_native kaskad_zig_native_abi_build)
    target_include_directories(kaskad_k3_native PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/../../zig/include")
    target_compile_definitions(kaskad_k3_native PRIVATE KASKAD_USE_ZIG_MUL_ADD_ABI=1)
    target_link_libraries(kaskad_k3_native PUBLIC kaskad_zig_native_abi)
    if(BUILD_TESTING)
        add_executable(kaskad-k3-zig-abi-tests tests/test_zig_abi.c)
        target_include_directories(kaskad-k3-zig-abi-tests PRIVATE include "${CMAKE_CURRENT_SOURCE_DIR}/../../zig/include")
        target_link_libraries(kaskad-k3-zig-abi-tests PRIVATE kaskad_k3_native)
        add_dependencies(kaskad-k3-zig-abi-tests kaskad_zig_native_abi_build)
        add_test(NAME kaskad-k3-zig-native-abi COMMAND kaskad-k3-zig-abi-tests)
    endif()
endif()
