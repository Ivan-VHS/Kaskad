cmake_minimum_required(VERSION 3.16)
project(KaskadStudio VERSION 0.1.0 LANGUAGES C)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)

add_library(kaskad_studio_catalog STATIC
    src/studio_catalog.c
    src/repository_contract.c
)
target_include_directories(kaskad_studio_catalog PUBLIC include)
if(MSVC)
    target_compile_options(kaskad_studio_catalog PRIVATE /W4 /sdl /utf-8)
else()
    target_compile_options(kaskad_studio_catalog PRIVATE
        -Wall -Wextra -Wpedantic -Wconversion -Wshadow)
endif()

if(WIN32)
    add_executable(kaskad_studio WIN32
        src/win32_main.c
        src/repository.c
        src/peer_bridge.c
    )
    target_include_directories(kaskad_studio PRIVATE include)
    target_compile_definitions(kaskad_studio PRIVATE
        UNICODE _UNICODE WINVER=0x0603 _WIN32_WINNT=0x0603)
    target_link_libraries(kaskad_studio PRIVATE
        kaskad_studio_catalog
        kaskad_workbench_catalog
        ivh_function_access
        kaskad_research_search
        user32 gdi32 comdlg32 comctl32 shell32 advapi32 ole32)
    install(TARGETS kaskad_studio RUNTIME DESTINATION .)
    if(MSVC)
        target_compile_options(kaskad_studio PRIVATE /W4 /sdl /utf-8)
    else()
        target_compile_options(kaskad_studio PRIVATE
            -Wall -Wextra -Wpedantic -Wconversion -Wshadow)
    endif()
else()
    message(STATUS "Kaskad Studio GUI is a native Win32 target; portable catalog tests remain available.")
endif()

include(CTest)
if(BUILD_TESTING)
    add_executable(kaskad_studio_catalog_tests tests/test_studio_catalog.c)
    target_link_libraries(kaskad_studio_catalog_tests PRIVATE kaskad_studio_catalog)
    add_test(NAME kaskad_studio_catalog COMMAND kaskad_studio_catalog_tests)

    add_executable(kaskad_studio_repository_tests tests/test_repository_contract.c)
    target_link_libraries(kaskad_studio_repository_tests PRIVATE kaskad_studio_catalog)
    add_test(NAME kaskad_studio_repository_contract COMMAND kaskad_studio_repository_tests)
endif()
