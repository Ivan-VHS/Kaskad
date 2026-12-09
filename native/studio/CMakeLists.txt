cmake_minimum_required(VERSION 3.16)
project(KaskadStudio LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_library(kaskad_studio_core STATIC
    src/catalog.cpp
    src/workspace.cpp
    src/search.cpp
)
target_include_directories(kaskad_studio_core
    PUBLIC include
    PRIVATE \${CMAKE_CURRENT_SOURCE_DIR}/../research_search/include
)
target_link_libraries(kaskad_studio_core PUBLIC kaskad_research_search)
if(MSVC)
    target_compile_options(kaskad_studio_core PRIVATE /W4 /permissive- /EHsc)
else()
    target_compile_options(kaskad_studio_core PRIVATE -Wall -Wextra -Wpedantic -Wconversion -Wshadow)
endif()

if(WIN32)
    add_executable(kaskad_studio WIN32 src/win32_main.cpp)
    target_include_directories(kaskad_studio PRIVATE
        \${CMAKE_CURRENT_SOURCE_DIR}/../function_access/include
        \${CMAKE_CURRENT_SOURCE_DIR}/../research_search/include
    )
    target_link_libraries(kaskad_studio PRIVATE
        kaskad_studio_core ivh_function_access
        user32 gdi32 comdlg32 shell32 ole32
    )
    target_compile_definitions(kaskad_studio PRIVATE
        UNICODE _UNICODE WINVER=0x0603 _WIN32_WINNT=0x0603
    )
    if(MSVC)
        target_compile_options(kaskad_studio PRIVATE /W4 /permissive- /EHsc /utf-8)
    else()
        target_compile_options(kaskad_studio PRIVATE -Wall -Wextra -Wpedantic -Wconversion -Wshadow)
    endif()
else()
    message(STATUS "Kaskad Studio desktop is a native Win32 target; its portable C++17 core and tests are available here.")
endif()

include(CTest)
if(BUILD_TESTING)
    add_executable(kaskad_studio_core_tests tests/test_core.cpp)
    target_link_libraries(kaskad_studio_core_tests PRIVATE kaskad_studio_core)
    if(MSVC)
        target_compile_options(kaskad_studio_core_tests PRIVATE /W4 /permissive- /EHsc)
    else()
        target_compile_options(kaskad_studio_core_tests PRIVATE -Wall -Wextra -Wpedantic -Wconversion -Wshadow)
    endif()
    add_test(NAME kaskad_studio_core COMMAND kaskad_studio_core_tests)
endif()
