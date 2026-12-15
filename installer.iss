; =====================================================
;  Schedule I - Traduction FR by Patouuu
;  Script Inno Setup (Steam AppID 3164500)
; =====================================================

#define MyAppName "Schedule I - Traduction FR"
#define MyAppVersion "1.0"
#define MyAppPublisher "Patouuu"
#define SteamAppId "3164500"
#define GameExe "Schedule I.exe"

[Setup]
AppId={{6B1F3C2A-9E4D-4C7B-A8F1-3164500F0A11}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={code:GetGameDir}
UsePreviousAppDir=no
DirExistsWarning=no
AppendDefaultDirName=no
DisableProgramGroupPage=yes
DisableReadyPage=yes
PrivilegesRequired=admin
OutputDir=Output
OutputBaseFilename=ScheduleI_FR_by_Patouuu_Setup
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
DisableWelcomePage=no
DisableFinishedPage=no
WizardImageFile=images\wizard_164.bmp,images\wizard_410.bmp
WizardSmallImageFile=images\small_55.bmp,images\small_138.bmp
WizardImageStretch=yes
UninstallDisplayName={#MyAppName} (by Patouuu)
; Le désinstalleur va dans ProgramData, pas dans le dossier du jeu
UninstallFilesDir={commonappdata}\Schedule I - Traduction FR by Patouuu

[Languages]
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"

[Messages]
fr.WelcomeLabel1=Bienvenue dans l'installation de Schedule I – Traduction FR
fr.WelcomeLabel2=Cet assistant va installer la traduction française complète du jeu (menus, dialogues, quêtes).%n%nTraduction FR by Patouuu.%n%nFerme le jeu avant de continuer.
fr.SelectDirLabel3=Schedule I a été cherché automatiquement via Steam. Vérifie que le dossier ci-dessous est bien celui du jeu (jeu complet ou démo Free Sample).
fr.FinishedHeadingLabel=Installation terminée
fr.FinishedLabel=La traduction FR by Patouuu est installée.%n%nLe premier lancement peut prendre 1 à 2 minutes : MelonLoader prépare ses fichiers, c'est normal.

[Files]
; Base commune (MelonLoader, version.dll, UserData, traduction)
Source: "ScheduleI_FR_by_Patouuu\*"; DestDir: "{app}"; Excludes: "\Mods\*,\UserLibs\*"; Flags: ignoreversion recursesubdirs createallsubdirs
; Jeu complet = IL2CPP (GameAssembly.dll présent)
Source: "ScheduleI_FR_by_Patouuu\Mods\*"; DestDir: "{app}\Mods"; Check: IsIl2Cpp; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "ScheduleI_FR_by_Patouuu\UserLibs\*"; DestDir: "{app}\UserLibs"; Check: IsIl2Cpp; Flags: ignoreversion recursesubdirs createallsubdirs
; Démo Free Sample = Mono (pas de GameAssembly.dll)
Source: "mod_mono\Mods\*"; DestDir: "{app}\Mods"; Check: not IsIl2Cpp; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "mod_mono\UserLibs\*"; DestDir: "{app}\UserLibs"; Check: not IsIl2Cpp; Flags: ignoreversion recursesubdirs createallsubdirs

[Run]
Filename: "steam://rungameid/{code:RunAppId}"; Description: "Lancer Schedule I maintenant"; Flags: shellexec postinstall nowait skipifsilent; Check: KnownGame

[UninstallDelete]
Type: filesandordirs; Name: "{app}\MelonLoader"
Type: filesandordirs; Name: "{app}\AutoTranslator"

[Code]
const
  FullAppId = '3164500';   { Schedule I (jeu complet) }
  DemoAppId = '3205720';   { Schedule I: Free Sample (démo) }

var
  FullDir, DemoDir: String;
  Scanned: Boolean;

{ Un dossier de jeu Unity : un .exe avec son dossier "<nom>_Data" à côté
  (marche pour le jeu complet comme pour la démo, quel que soit le nom de l'exe). }
function IsGameDir(const Dir: String): Boolean;
var
  FR: TFindRec;
  Base: String;
begin
  Result := False;
  if (Dir = '') or (not DirExists(Dir)) then Exit;
  if FindFirst(AddBackslash(Dir) + '*.exe', FR) then
  try
    repeat
      Base := Copy(FR.Name, 1, Length(FR.Name) - 4);
      if DirExists(AddBackslash(Dir) + Base + '_Data') then begin Result := True; Exit; end;
    until not FindNext(FR);
  finally
    FindClose(FR);
  end;
end;

{ Valeur entre guillemets d'une ligne VDF/ACF :  "clé"  "valeur" }
function VdfValue(Line: String): String;
var
  i, q: Integer;
begin
  Result := '';
  q := 0;
  for i := 1 to Length(Line) do
  begin
    if Line[i] = '"' then
      q := q + 1
    else if q = 3 then
      Result := Result + Line[i];
  end;
  StringChangeEx(Result, '\\', '\', True);
end;

function FromUninstallKey(const AppId: String): String;
var
  Key, Dir: String;
begin
  Result := '';
  Key := 'SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Steam App ' + AppId;
  if RegQueryStringValue(HKLM32, Key, 'InstallLocation', Dir) and IsGameDir(Dir) then
    Result := Dir
  else if IsWin64 and RegQueryStringValue(HKLM64, Key, 'InstallLocation', Dir) and IsGameDir(Dir) then
    Result := Dir;
end;

{ Lit steamapps\appmanifest_<AppId>.acf d'une bibliothèque et renvoie le dossier du jeu. }
function FromManifest(const Lib, AppId: String): String;
var
  Lines: TArrayOfString;
  i: Integer;
  Dir: String;
begin
  Result := '';
  if LoadStringsFromFile(AddBackslash(Lib) + 'steamapps\appmanifest_' + AppId + '.acf', Lines) then
    for i := 0 to GetArrayLength(Lines) - 1 do
      if Pos('"installdir"', Lines[i]) > 0 then
      begin
        Dir := AddBackslash(Lib) + 'steamapps\common\' + VdfValue(Lines[i]);
        if IsGameDir(Dir) then Result := Dir;
        Exit;
      end;
end;

procedure ScanSteam;
var
  SteamPath, Lib: String;
  Lines: TArrayOfString;
  Libs: array of String;
  i, n: Integer;
begin
  if Scanned then Exit;
  Scanned := True;
  FullDir := FromUninstallKey(FullAppId);
  DemoDir := FromUninstallKey(DemoAppId);
  if (FullDir <> '') and (DemoDir <> '') then Exit;

  if not RegQueryStringValue(HKCU, 'Software\Valve\Steam', 'SteamPath', SteamPath) then
    if not RegQueryStringValue(HKLM32, 'SOFTWARE\Valve\Steam', 'InstallPath', SteamPath) then
      Exit;
  StringChangeEx(SteamPath, '/', '\', True);

  n := 1;
  SetArrayLength(Libs, 1);
  Libs[0] := SteamPath;
  if LoadStringsFromFile(AddBackslash(SteamPath) + 'steamapps\libraryfolders.vdf', Lines) then
    for i := 0 to GetArrayLength(Lines) - 1 do
      if Pos('"path"', Lines[i]) > 0 then
      begin
        n := n + 1;
        SetArrayLength(Libs, n);
        Libs[n - 1] := VdfValue(Lines[i]);
      end;

  for i := 0 to n - 1 do
  begin
    Lib := Libs[i];
    if FullDir = '' then FullDir := FromManifest(Lib, FullAppId);
    if DemoDir = '' then DemoDir := FromManifest(Lib, DemoAppId);
    { secours : dossiers aux noms habituels }
    if (FullDir = '') and IsGameDir(AddBackslash(Lib) + 'steamapps\common\Schedule I') then
      FullDir := AddBackslash(Lib) + 'steamapps\common\Schedule I';
    if (DemoDir = '') and IsGameDir(AddBackslash(Lib) + 'steamapps\common\Schedule I Demo') then
      DemoDir := AddBackslash(Lib) + 'steamapps\common\Schedule I Demo';
    if (DemoDir = '') and IsGameDir(AddBackslash(Lib) + 'steamapps\common\Schedule I Free Sample') then
      DemoDir := AddBackslash(Lib) + 'steamapps\common\Schedule I Free Sample';
  end;
end;

{ Version payante = IL2CPP ; démo Free Sample = Mono. }
function IsIl2Cpp: Boolean;
begin
  Result := FileExists(ExpandConstant('{app}\GameAssembly.dll'));
end;

function GetGameDir(Param: String): String;
begin
  ScanSteam;
  if FullDir <> '' then Result := FullDir
  else if DemoDir <> '' then Result := DemoDir
  else Result := ExpandConstant('{autopf32}') + '\Steam\steamapps\common\Schedule I';
end;

function SameDir(const A, B: String): Boolean;
begin
  Result := (A <> '') and (CompareText(RemoveBackslashUnlessRoot(A), RemoveBackslashUnlessRoot(B)) = 0);
end;

{ Pour le bouton "Lancer le jeu" : lance la bonne version (complet ou démo). }
function KnownGame: Boolean;
begin
  ScanSteam;
  Result := SameDir(ExpandConstant('{app}'), FullDir) or SameDir(ExpandConstant('{app}'), DemoDir);
end;

function RunAppId(Param: String): String;
begin
  if SameDir(ExpandConstant('{app}'), DemoDir) then Result := DemoAppId else Result := FullAppId;
end;

function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if (CurPageID = wpSelectDir) and (not IsGameDir(WizardDirValue)) then
    Result := MsgBox('Schedule I est introuvable dans ce dossier.' + #13#10 +
      'Ce n''est probablement pas le dossier du jeu (complet ou Free Sample).' + #13#10#13#10 +
      'Installer quand même ?', mbConfirmation, MB_YESNO) = IDYES;
end;
