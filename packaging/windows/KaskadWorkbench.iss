#ifndef AppVersion
  #define AppVersion "0.3.0"
#endif
#ifndef RepoRoot
  #define RepoRoot "."
#endif

[Setup]
AppId={{B3FAD67B-7E1A-4BE9-9E1A-97D2D4F0C3A1}
AppName=Kaskad Workbench
AppVersion={#AppVersion}
AppPublisher=Ivan-VHS
AppPublisherURL=https://github.com/Ivan-VHS/Kaskad
AppSupportURL=https://github.com/Ivan-VHS/Kaskad/issues
DefaultDirName={localappdata}\Programs\Ivan-VHS\Kaskad Workbench
DefaultGroupName=Kaskad Workbench
UninstallDisplayName=Kaskad Workbench
UninstallDisplayIcon={app}\Kaskad-Workbench.exe
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir={#RepoRoot}\dist\installer
OutputBaseFilename=Kaskad-Workbench-{#AppVersion}-Setup-x64
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
DisableProgramGroupPage=yes
CloseApplications=force
RestartApplications=no
SetupLogging=yes
VersionInfoCompany=Ivan-VHS
VersionInfoDescription=Kaskad Workbench exact K3 research desktop
VersionInfoProductName=Kaskad Workbench
VersionInfoProductVersion={#AppVersion}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked

[Files]
Source: "{#RepoRoot}\dist\Kaskad-Workbench.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#RepoRoot}\README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#RepoRoot}\desktop\WORKBENCH_DESIGN.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\Kaskad Workbench"; Filename: "{app}\Kaskad-Workbench.exe"
Name: "{autodesktop}\Kaskad Workbench"; Filename: "{app}\Kaskad-Workbench.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\Kaskad-Workbench.exe"; Description: "Launch Kaskad Workbench"; Flags: nowait postinstall skipifsilent