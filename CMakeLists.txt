cmake_minimum_required(VERSION 3.16)
project(KaskadNativeAccess LANGUAGES C)
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)

include(CTest)
add_subdirectory(native/k3)

add_subdirectory(native/research_search)
add_subdirectory(native/function_access)
add_subdirectory(native/research_workbench)
