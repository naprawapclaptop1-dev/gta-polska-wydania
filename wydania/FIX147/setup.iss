[Setup]
AppId=GTA_POLSKA_LOCAL
AppName=GTA POLSKA
AppVersion=0.2.86
DefaultDirName={localappdata}\Programs\GTA POLSKA
DisableDirPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputBaseFilename=GTA_POLSKA_FIX147_Setup
Compression=lzma2
SolidCompression=yes
SetupIconFile={#Payload}\gta_polska.ico
UninstallDisplayIcon={app}\gta_polska.ico
[Languages]
Name: "polish"; MessagesFile: "compiler:Languages\Polish.isl"
[Files]
Source: "{#Payload}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
[Icons]
Name: "{autoprograms}\GTA POLSKA"; Filename: "{app}\GTA_POLSKA.exe"; IconFilename: "{app}\gta_polska.ico"
Name: "{autodesktop}\GTA POLSKA"; Filename: "{app}\GTA_POLSKA.exe"; IconFilename: "{app}\gta_polska.ico"
[Run]
Filename: "{app}\GTA_POLSKA.exe"; Description: "Uruchom GTA POLSKA"; Flags: nowait postinstall skipifsilent
