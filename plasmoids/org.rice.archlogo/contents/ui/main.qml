import QtQuick
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    preferredRepresentation: fullRepresentation

    fullRepresentation: Item {
        implicitWidth: 24
        implicitHeight: 24

        Image {
            anchors.centerIn: parent
            width: 19
            height: 19
            source: Qt.resolvedUrl("../icons/arch-white.svg")
            sourceSize.width: 19
            sourceSize.height: 19
            fillMode: Image.PreserveAspectFit
            smooth: true
        }
    }
}
