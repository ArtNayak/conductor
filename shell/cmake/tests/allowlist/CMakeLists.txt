# Configure-only check of conductor_check_qt_allowlist.
# cmake -S . -B <dir> -DMODULE=Core   must succeed; -DMODULE=Graphs must fail.
cmake_minimum_required(VERSION 3.28)
project(allowlist_test NONE)

include(${CMAKE_CURRENT_SOURCE_DIR}/../../QtAllowlist.cmake)

add_library(Qt6::${MODULE} INTERFACE IMPORTED)
add_library(probe INTERFACE)
target_link_libraries(probe INTERFACE Qt6::${MODULE})
conductor_check_qt_allowlist(probe)
