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
UninstallDisplayName={#MyAppName} (by Patouuu)

[Languages]
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"

[Messages]
fr.WelcomeLabel1=Bienvenue dans l'installation de Schedule I – Traduction FR
fr.WelcomeLabel2=Cet assistant va installer la traduction française complète du jeu (menus, dialogues, quêtes).%n%nTraduction FR by Patouuu.%n%nFerme le jeu avant de continuer.
fr.SelectDirLabel3=Schedule I a été cherché automatiquement via Steam. Vérifie que le dossier ci-dessous est bien celui du jeu (il doit contenir « Schedule I.exe »).
fr.FinishedHeadingLabel=Installation terminée
fr.FinishedLabel=La traduction FR by Patouuu est installée.%n%nLe premier lancement peut prendre 1 à 2 minutes : MelonLoader prépare ses fichiers, c'est normal.

[Files]
Source: "ScheduleI_FR_by_Patouuu\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Run]
Filename: "steam://rungameid/{#SteamAppId}"; Description: "Lancer Schedule I maintenant"; Flags: shellexec postinstall nowait skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}\MelonLoader"
Type: filesandordirs; Name: "{app}\AutoTranslator"

[Code]
const
  GameFolder = 'Schedule I';

function IsGameDir(const Dir: String): Boolean;
begin
  Result := (Dir <> '') and FileExists(AddBackslash(Dir) + '{#GameExe}');
end;

{ Renvoie la valeur entre guillemets d'une ligne VDF du type  "path"  "D:\\SteamLibrary" }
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

function FromUninstallKey(var Dir: String): Boolean;
var
  Key: String;
begin
  Key := 'SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Steam App {#SteamAppId}';
  Result := RegQueryStringValue(HKLM32, Key, 'InstallLocation', Dir) and IsGameDir(Dir);
  if (not Result) and IsWin64 then
    Result := RegQueryStringValue(HKLM64, Key, 'InstallLocation', Dir) and IsGameDir(Dir);
end;

function FromSteamLibraries(var Dir: String): Boolean;
var
  SteamPath, Cand: String;
  Lines: TArrayOfString;
  i: Integer;
begin
  Result := False;
  if not RegQueryStringValue(HKCU, 'Software\Valve\Steam', 'SteamPath', SteamPath) then
    if not RegQueryStringValue(HKLM32, 'SOFTWARE\Valve\Steam', 'InstallPath', SteamPath) then
      Exit;
  StringChangeEx(SteamPath, '/', '\', True);

  Cand := AddBackslash(SteamPath) + 'steamapps\common\' + GameFolder;
  if IsGameDir(Cand) then begin Dir := Cand; Result := True; Exit; end;

  if LoadStringsFromFile(AddBackslash(SteamPath) + 'steamapps\libraryfolders.vdf', Lines) then
    for i := 0 to GetArrayLength(Lines) - 1 do
      if Pos('"path"', Lines[i]) > 0 then
      begin
        Cand := AddBackslash(VdfValue(Lines[i])) + 'steamapps\common\' + GameFolder;
        if IsGameDir(Cand) then begin Dir := Cand; Result := True; Exit; end;
      end;
end;

function GetGameDir(Param: String): String;
begin
  if FromUninstallKey(Result) then Exit;
  if FromSteamLibraries(Result) then Exit;
  Result := ExpandConstant('{autopf32}') + '\Steam\steamapps\common\' + GameFolder;
end;

function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if (CurPageID = wpSelectDir) and (not IsGameDir(WizardDirValue)) then
    Result := MsgBox('« {#GameExe} » est introuvable dans ce dossier.' + #13#10 +
      'Ce n''est probablement pas le dossier du jeu.' + #13#10#13#10 +
      'Installer quand même ?', mbConfirmation, MB_YESNO) = IDYES;
end;
