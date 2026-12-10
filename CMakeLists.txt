cmake_minimum_required(VERSION 3.16)
project(KaskadNativeAccess LANGUAGES C)

# Keep the native desktop executable independent of a separately installed
# Visual C++ dynamic runtime. All repository native libraries are static.
if(MSVC)
    set(CMAKE_MSVC_RUNTIME_LIBRARY "MultiThreaded$<$<CONFIG:Debug>:Debug>")
endif()
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)

include(CTest)
add_subdirectory(native/research_search)
add_subdirectory(native/function_access)
add_subdirectory(native/research_workbench)
add_subdirectory(native/studio)
