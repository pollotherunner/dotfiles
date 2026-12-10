import QtQuick
import org.kde.plasma.plasmoid
import org.kde.taskmanager as TaskManager

PlasmoidItem {
    id: root
    preferredRepresentation: fullRepresentation

    TaskManager.VirtualDesktopInfo {
        id: vdi
    }

    fullRepresentation: Item {
        implicitWidth: row.implicitWidth + 14
        implicitHeight: 24

        Row {
            id: row
            anchors.centerIn: parent
            spacing: 5

            Repeater {
                model: vdi.numberOfDesktops

                delegate: Rectangle {
                    width: 6
                    height: 6
                    radius: 3
                    color: String(vdi.desktopIds[index]) === String(vdi.currentDesktop)
                           ? "#ffffff"
                           : Qt.rgba(1, 1, 1, 0.28)
                    Behavior on color { ColorAnimation { duration: 120 } }
                }
            }
        }
    }
}
