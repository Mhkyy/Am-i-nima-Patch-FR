@echo off
chcp 65001 >nul
title Am I Nima - Traduction française - Installation
cd /d "%~dp0"
echo.
echo  ==========================================
echo    Am I Nima - Traduction française (VF)
echo  ==========================================
echo.
set "DATA="
if not "%~1"=="" if exist "%~1\Am I Nima_Data\data.unity3d" set "DATA=%~1\Am I Nima_Data"
if not defined DATA call :cherche
if not defined DATA goto :manuel
goto :go

:cherche
for %%L in (C D E F G H I J K L) do (
  for %%P in ("%%L:\SteamLibrary" "%%L:\Steam" "%%L:\Program Files (x86)\Steam" "%%L:\Program Files\Steam" "%%L:\Games\Steam" "%%L:\Jeux\Steam") do (
    if exist "%%~P\steamapps\common\Am I Nima\Am I Nima_Data\data.unity3d" if not defined DATA set "DATA=%%~P\steamapps\common\Am I Nima\Am I Nima_Data"
  )
)
exit /b

:manuel
echo  Le dossier du jeu n'a pas été trouvé automatiquement.
echo.
echo  Dans Steam : clic droit sur Am I Nima ^> Gérer ^> Parcourir les fichiers locaux.
echo  Copie le chemin de ce dossier (barre d'adresse de l'explorateur) et colle-le ici.
echo.
set /p "GAMEDIR=Chemin du dossier du jeu : "
set "GAMEDIR=%GAMEDIR:"=%"
if exist "%GAMEDIR%\Am I Nima_Data\data.unity3d" set "DATA=%GAMEDIR%\Am I Nima_Data"
if not defined DATA (
  echo.
  echo  Impossible de trouver Am I Nima_Data\data.unity3d dans ce dossier.
  echo.
  pause
  exit /b 1
)

:go
echo  Jeu trouvé : %DATA%
echo.
echo  IMPORTANT : ferme le jeu avant de continuer.
echo  Une sauvegarde des fichiers d'origine est créée automatiquement
echo  (fichiers .backup_vf), il faut environ 600 Mo d'espace libre.
echo.
pause
echo.
"%~dp0outils\vfpatch.exe" install "%DATA%" "%~dp0outils\vf.patch"
if errorlevel 1 (
  echo.
  echo  L'installation a échoué. Rien n'a été cassé : tu peux relancer
  echo  DESINSTALLER.bat pour revenir à l'état d'origine.
  echo.
  pause
  exit /b 1
)
echo.
pause
