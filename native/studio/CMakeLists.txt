cmake_minimum_required(VERSION 3.16)
project(KaskadStudio LANGUAGES C)

include("${CMAKE_CURRENT_LIST_DIR}/../cmake/KaskadWarnings.cmake")
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)
add_library(kaskad_plot_engine STATIC src/plot_engine.c include/plot_engine.h)
target_include_directories(kaskad_plot_engine PUBLIC include)

# Reuse the root K3 target when Studio is part of the repository build.
# A focused standalone Studio build still creates the same canonical library.
if(NOT TARGET kaskad_k3_native)
  add_library(kaskad_k3_native STATIC ../k3/src/k3.c ../k3/include/kaskad/k3.h)
  target_include_directories(kaskad_k3_native PUBLIC ../k3/include)
endif()

add_library(kaskad_studio_k3_workspace STATIC
    src/k3_workspace.c
    include/kaskad_studio/k3_workspace.h
)
target_include_directories(kaskad_studio_k3_workspace PUBLIC include)
target_link_libraries(kaskad_studio_k3_workspace PUBLIC kaskad_k3_native)
kaskad_apply_warnings(kaskad_plot_engine UTF8)
kaskad_apply_warnings(kaskad_k3_native STRICT UTF8)
kaskad_apply_warnings(kaskad_studio_k3_workspace STRICT UTF8)
if(NOT WIN32)
  target_link_libraries(kaskad_plot_engine PUBLIC m)
endif()
if(WIN32)
  add_executable(kaskad_studio WIN32 src/studio_main.c)
  target_link_libraries(kaskad_studio PRIVATE kaskad_plot_engine kaskad_studio_k3_workspace user32 gdi32 comdlg32 comctl32)
  target_compile_definitions(kaskad_studio PRIVATE UNICODE _UNICODE WINVER=0x0603 _WIN32_WINNT=0x0603)
  kaskad_apply_warnings(kaskad_studio UTF8)
  install(TARGETS kaskad_studio RUNTIME DESTINATION .)
else()
  message(STATUS "Kaskad Studio desktop shell is native Win32; portable Plot Engine and tests are enabled.")
endif()
include(CTest)
if(BUILD_TESTING)
  add_executable(kaskad_plot_engine_tests tests/test_plot_engine.c)
  target_link_libraries(kaskad_plot_engine_tests PRIVATE kaskad_plot_engine)
  add_test(NAME kaskad_plot_engine COMMAND kaskad_plot_engine_tests)

  add_executable(kaskad_studio_k3_workspace_tests tests/test_k3_workspace.c)
  target_link_libraries(kaskad_studio_k3_workspace_tests PRIVATE kaskad_studio_k3_workspace)
  kaskad_apply_warnings(kaskad_studio_k3_workspace_tests UTF8)
  add_test(NAME kaskad_studio_k3_workspace COMMAND kaskad_studio_k3_workspace_tests)
endif()
