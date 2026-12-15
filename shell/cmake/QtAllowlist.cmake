# ADR-0015: only these Qt modules (LGPL) may be linked; GPL-only ones fail configure.
set(CONDUCTOR_QT_ALLOWED Core Gui Qml Quick QuickControls2 QuickLayouts QuickShapes
    Network WebSockets Svg Concurrent Test)

function(conductor_check_qt_allowlist target)
    get_target_property(_libs ${target} LINK_LIBRARIES)
    get_target_property(_iface ${target} INTERFACE_LINK_LIBRARIES)
    foreach(_lib IN LISTS _libs _iface)
        if(_lib MATCHES "^Qt6::(.+)$")
            # qt_add_qml_module links the private part (QmlPrivate) of an allowed module.
            string(REGEX REPLACE "Private$" "" _module "${CMAKE_MATCH_1}")
            if(NOT _module IN_LIST CONDUCTOR_QT_ALLOWED)
                message(FATAL_ERROR "Qt module ${_module} is not in the ADR-0015 allowlist")
            endif()
        endif()
    endforeach()
endfunction()
