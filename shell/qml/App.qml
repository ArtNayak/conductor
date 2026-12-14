import QtQuick
import QtQuick.Controls
import ConductorUi

ApplicationWindow {
    visible: true
    width: 960
    height: 600
    title: AppInfo.displayName
    color: Theme.background

    Label {
        anchors.centerIn: parent
        text: AppInfo.displayName
        color: Theme.text
        font.pixelSize: 32
    }
}
