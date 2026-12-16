#include "searchbackend.h"
#include <QDebug>
#include <QUrl>
#include <QTimer>
#include <QProcessEnvironment>
#include <QMap>
// SME_SIGNATURE=gr00t-user-706
SearchBackend::SearchBackend(QObject* parent)
    : QObject(parent)
    , m_process(nullptr)
    , m_running(false)
{
    m_allowedArgs = QStringList()
    << "--ALL" << "-A" << "ALL" << "A"
    << "--all" << "all"
    << "--pipe" << "pipe"
    << "--aliases" << "-a" << "aliases" << "a"
    << "--builtins" << "-b" << "builtins" << "b"
    << "--command" << "-c" << "command" << "c"
    << "--files" << "-F" << "files" << "F"
    << "--functions" << "-f" << "functions" << "f"

    << "--help" << "-h" << "help" << "h"

    << "--home" << "-H" << "home" << "H"
    << "--installed" << "-i" << "installed" << "i"

    << "--manpages" << "--man" << "-M" << "manpages" << "man" << "M"

    << "--modules" << "-m" << "modules" << "m"

    << "--process" << "-x" << "process" << "x"

    << "--packages" << "-p" << "--pkg" << "packages" << "pkg" << "p"
    << "--apt" << "--pacman" << "--dnf" << "--zypper" << "--apk"
    << "--apt-installed" << "--apt-not-installed" << "--apt-files"
    << "--pacman-installed" << "--pacman-not-installed" << "--pacman-files"
    << "--dnf-installed" << "--dnf-not-installed" << "--dnf-files"
    << "--zypper-installed" << "--zypper-not-installed" << "--zypper-files"
    << "--apk-installed" << "--apk-not-installed" << "--apk-files"
    << "--pkg-full" << "--include" << "--exclude"

    << "--path" << "-P" << "path" << "P"
    << "--custom-path" << "custom-path"

    << "--systemd" << "-s" << "systemd" << "s"

    << "--system" << "-R" << "system" << "R"

    << "--excludeDotFiles" << "--nodot" << "excludeDotFiles" << "nodot"

    // refined system search flags
    << "--usr" << "-U" << "usr" << "U"
    << "--etc" << "-E" << "etc" << "E"
    << "--var" << "-V" << "var" << "V"
    << "--opt" << "-O" << "opt" << "O"
    << "--boot" << "-B" << "boot" << "B"
    << "--lib" << "-L" << "lib" << "L"
    << "--bin" << "bin"
    << "--sbin" << "sbin"

    << "--not-installed" << "-n" << "not-installed" << "n"
    << "--environment" << "--env" << "-e" << "environment" << "env" << "e"
    << "--prefix" << "-t" << "prefix" << "t"
    << "--less" << "less"
    << "--sort" << "sort"
    << "--glob" << "glob"
    << "--type" << "type"
    << "--full-help" << "full-help"
    << "-v" << "--version" << "version";
}
void SearchBackend::runSearch(const QString& args)
{
    clearOutput();
    QStringList argList = QProcess::splitCommand(args);
    if (argList.isEmpty()) {
        appendOutput("Error: Enter at least one search flag. Use --help for available flags\n");
        return;
    }

    // Friendly GUI aliases are accepted for the first flag. Remaining tokens are
    // passed through so the CLI can collect all flags and independent terms.
    const QMap<QString, QString> aliases = {
        {"ALL", "--ALL"}, {"A", "--ALL"}, {"all", "--all"},
        {"aliases", "--aliases"}, {"a", "--aliases"},
        {"builtins", "--builtins"}, {"b", "--builtins"},
        {"command", "--command"}, {"c", "--command"},
        {"files", "--files"}, {"F", "--files"},
        {"functions", "--functions"}, {"f", "--functions"},
        {"help", "--help"}, {"h", "--help"},
        {"home", "--home"}, {"H", "--home"},
        {"installed", "--installed"}, {"i", "--installed"},
        {"manpages", "--manpages"}, {"man", "--manpages"}, {"M", "--manpages"},
        {"modules", "--modules"}, {"m", "--modules"},
        {"process", "--process"}, {"x", "--process"},
        {"packages", "--packages"}, {"pkg", "--packages"}, {"p", "--packages"},
        {"include", "--include"}, {"exclude", "--exclude"},
        {"path", "--path"}, {"P", "--path"},
        {"custom-path", "--custom-path"},
        {"systemd", "--systemd"}, {"s", "--systemd"},
        {"system", "--system"}, {"R", "--system"},
        {"usr", "--usr"}, {"U", "--usr"}, {"etc", "--etc"}, {"E", "--etc"},
        {"var", "--var"}, {"V", "--var"}, {"opt", "--opt"}, {"O", "--opt"},
        {"boot", "--boot"}, {"B", "--boot"}, {"lib", "--lib"}, {"L", "--lib"},
        {"bin", "--bin"}, {"sbin", "--sbin"},
        {"not-installed", "--not-installed"}, {"n", "--not-installed"},
        {"environment", "--environment"}, {"env", "--environment"}, {"e", "--environment"},
        {"prefix", "--prefix"}, {"t", "--prefix"},
        {"type", "--type"}, {"less", "--less"}, {"sort", "--sort"},
        {"pipe", "--pipe"}, {"glob", "--glob"}
    };
    if (!argList.isEmpty() && aliases.contains(argList.first()))
        argList[0] = aliases.value(argList.first());

    // Enforce the allowlist on every flag token; tokens after "--" are search terms.
    for (int i = 0; i < argList.size(); ++i) {
        if (argList.at(i) == "--")
            break;
        if (argList.at(i).startsWith('-') && !m_allowedArgs.contains(argList.at(i))) {
            appendOutput("Error: flag not allowed by this GUI: " + argList.at(i) + "\nUse --help for available flags\n");
            return;
        }
    }

    if (m_process && m_running) {
        m_process->terminate();
        m_process->waitForFinished(1000);
        delete m_process;
    }

    m_process = new QProcess(this);
    QProcessEnvironment env = QProcessEnvironment::systemEnvironment();
    env.insert("SMECLI_GUI_MODE", "1");
    m_process->setProcessEnvironment(env);
    // The CLI backend is configurable via SME_GUI_CLI; default to the zsh CLI.
    QString program = qEnvironmentVariable("SME_GUI_CLI");
    if (program.isEmpty())
        program = "showMeEverything";
    m_process->setProgram(program);
    m_process->setArguments(argList);

    connect(m_process, &QProcess::readyReadStandardOutput, this,
        &SearchBackend::onReadyReadStandardOutput);
    connect(m_process, &QProcess::readyReadStandardError, this,
        &SearchBackend::onReadyReadStandardError);
    connect(m_process,
        QOverload<int, QProcess::ExitStatus>::of(&QProcess::finished), this,
        &SearchBackend::onProcessFinished);

    setRunning(true);
    m_process->start();
}

void SearchBackend::runHelp() { runSearch("--help"); }

void SearchBackend::clearOutput()
{
    m_output.clear();
    emit outputChanged();
    emit outputCleared();
}

void SearchBackend::onProcessFinished(int exitCode,
    QProcess::ExitStatus exitStatus)
{
    setRunning(false);
    if (exitStatus == QProcess::CrashExit) {
        appendOutput("\n\n--- Process crashed ---\n");
    } else if (exitCode != 0) {
        appendOutput("\n\n--- Process finished with exit code: " + QString::number(exitCode) + " ---\n");
    }
}
void SearchBackend::onReadyReadStandardOutput()
{
    if (m_process) {
        QString data = QString::fromUtf8(m_process->readAllStandardOutput());
        // Split into lines and emit each line
        QStringList lines = data.split('\n', Qt::KeepEmptyParts);
        for (const QString& line : lines) {
            emit outputLine(line);
        }
        // Also accumulate full output for save/copy
        m_output += data;
        emit outputChanged();
    }
}
void SearchBackend::onReadyReadStandardError()
{
    if (m_process) {
        QString data = QString::fromUtf8(m_process->readAllStandardError());
        m_output += data;
        emit outputChanged();
        emit outputLine(data);
    }
}
void SearchBackend::appendOutput(const QString& text)
{
    m_output += text;
    emit outputChanged();
    emit outputLine(text);
}

void SearchBackend::setRunning(bool running)
{
    if (m_running != running) {
        m_running = running;
        emit runningChanged();
    }
}
void SearchBackend::saveToFile(const QString& fileUrlString)
{
    QUrl url = QUrl::fromUserInput(fileUrlString);
    QString localPath = url.toLocalFile();
    if (localPath.isEmpty()) {
        appendOutput("Error: Invalid file path.\n");
        return;
    }

    QFile file(localPath);
    if (file.open(QIODevice::WriteOnly | QIODevice::Text)) {
        QTextStream out(&file);
        out << m_output;
        file.close();
        appendOutput("Saved to " + localPath + "\n");
    } else {
        appendOutput("Error: Could not save to " + localPath + "\nReason: " + file.errorString() + "\n");
    }
}

QString SearchBackend::getFullOutput() const { return m_output; }
void SearchBackend::copyToClipboard()
{
    QClipboard* clipboard = QGuiApplication::clipboard();
    clipboard->setText(m_output);
    appendOutput("--- Copied to clipboard ---\n");
}
void SearchBackend::stopSearch() {
        if (m_process && m_running){
            m_process->terminate();  //SIGTERM
            // If SIGTERM doesn't work after 2 seconds, kill it
            QTimer::singleShot(2000, this, [this]() {
                if (m_running && m_process)
                    m_process->kill();
            });
            appendOutput("\n--- Search interrupted by user ---\n");
        }
}
