cmake_minimum_required(VERSION 3.28)
project(conductor VERSION 0.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(Qt6 6.8 REQUIRED COMPONENTS Core Gui Qml Quick QuickControls2)

qt_standard_project_setup(REQUIRES 6.8)

set_source_files_properties(qml/components/Theme.qml PROPERTIES QT_QML_SINGLETON_TYPE TRUE)

qt_add_executable(conductor src/main.cpp src/core/AppInfo.h resources/resources.qrc)
qt_add_qml_module(conductor
    URI ConductorUi
    QML_FILES qml/App.qml qml/components/Theme.qml
)
target_compile_definitions(conductor PRIVATE PROJECT_VERSION="${PROJECT_VERSION}")
target_link_libraries(conductor PRIVATE Qt6::Core Qt6::Gui Qt6::Qml Qt6::Quick Qt6::QuickControls2)

# ADR-0015: only these Qt modules (LGPL) may be linked; GPL-only ones fail configure.
set(CONDUCTOR_QT_ALLOWED Core Gui Qml Quick QuickControls2 QuickLayouts QuickShapes
    Network WebSockets Svg Concurrent Test)
get_target_property(_libs conductor LINK_LIBRARIES)
foreach(_lib IN LISTS _libs)
    if(_lib MATCHES "^Qt6::(.+)$")
        # qt_add_qml_module links the private part (QmlPrivate) of an allowed module.
        string(REGEX REPLACE "Private$" "" _module "${CMAKE_MATCH_1}")
        if(NOT _module IN_LIST CONDUCTOR_QT_ALLOWED)
            message(FATAL_ERROR "Qt module ${_module} is not in the ADR-0015 allowlist")
        endif()
    endif()
endforeach()
