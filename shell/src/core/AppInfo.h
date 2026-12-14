#pragma once

#include <QObject>
#include <QString>

// Product constants (docs/specs/NAMING.md): the only place the display name is written in C++.
class AppInfo : public QObject {
    Q_OBJECT
    Q_PROPERTY(QString displayName READ displayName CONSTANT)
    Q_PROPERTY(QString version READ version CONSTANT)

public:
    using QObject::QObject;

    QString displayName() const { return QStringLiteral("Conductor"); }
    QString version() const { return QStringLiteral(PROJECT_VERSION); }
};
