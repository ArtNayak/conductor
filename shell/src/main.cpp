#include <QGuiApplication>
#include <QIcon>
#include <QQmlApplicationEngine>
#include <QQmlContext>

#include "core/AppInfo.h"

int main(int argc, char* argv[])
{
    QGuiApplication app(argc, argv);
    AppInfo info;
    app.setApplicationName(info.displayName());
    app.setApplicationVersion(info.version());
    QIcon icon;
    for (int size : { 16, 32, 48, 64, 128, 256, 512 })
        icon.addFile(QStringLiteral(":/icons/icon-%1.png").arg(size));
    app.setWindowIcon(icon);

    QQmlApplicationEngine engine;
    engine.rootContext()->setContextProperty(QStringLiteral("AppInfo"), &info);
    QObject::connect(
        &engine, &QQmlApplicationEngine::objectCreationFailed, &app, [] { QCoreApplication::exit(1); },
        Qt::QueuedConnection);
    engine.loadFromModule("ConductorUi", "App");
    return app.exec();
}
