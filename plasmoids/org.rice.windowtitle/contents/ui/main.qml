import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.taskmanager as TaskManager
import org.kde.kirigami as Kirigami

PlasmoidItem {
    id: root
    preferredRepresentation: fullRepresentation

    property string windowTitle: ""

    TaskManager.TasksModel {
        id: tasksModel
        filterByCurrentVirtualDesktop: false
        filterByActivity: false
        filterByScreen: false
    }

    function refresh(): void {
        var idx = tasksModel.activeTask;
        var t = "";
        try {
            t = tasksModel.data(idx, 0) || "";
        } catch (e) {
            t = "";
        }
        windowTitle = t;
    }

    Component.onCompleted: refresh()

    Connections {
        target: tasksModel
        function onActiveTaskChanged(): void {
            root.refresh();
        }
    }

    Timer {
        interval: 500
        running: true
        repeat: true
        onTriggered: root.refresh()
    }

    fullRepresentation: Item {
        id: container
        Layout.fillWidth: true
        implicitWidth: 240
        implicitHeight: 24

        function panelRoot(): Item {
            var item = container;
            while (item.parent) {
                item = item.parent;
            }
            return item;
        }

        Text {
            id: label
            anchors.verticalCenter: parent.verticalCenter
            text: root.windowTitle
            color: Kirigami.Theme.textColor
            opacity: 0.92
            font: Kirigami.Theme.defaultFont
            elide: Text.ElideRight
            maximumLineCount: 1
            width: Math.min(implicitWidth, 640)

            // centraliza o texto no meio do painel (não só no espaço livre)
            x: {
                var panel = container.panelRoot();
                var originX = container.mapToItem(panel, 0, 0).x;
                var ideal = panel.width / 2 - width / 2 - originX;
                return Math.round(Math.max(4, Math.min(container.width - width - 4, ideal)));
            }
        }
    }
}
