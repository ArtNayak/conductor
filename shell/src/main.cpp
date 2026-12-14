#include <QGuiApplication>
#include <QQmlApplicationEngine>
#include <QQmlContext>

#include "core/AppInfo.h"

int main(int argc, char* argv[])
{
    QGuiApplication app(argc, argv);
    AppInfo info;
    app.setApplicationName(info.displayName());
    app.setApplicationVersion(info.version());

    QQmlApplicationEngine engine;
    engine.rootContext()->setContextProperty(QStringLiteral("AppInfo"), &info);
    QObject::connect(
        &engine, &QQmlApplicationEngine::objectCreationFailed, &app, [] { QCoreApplication::exit(1); },
        Qt::QueuedConnection);
    engine.loadFromModule("ConductorUi", "App");
    return app.exec();
}
