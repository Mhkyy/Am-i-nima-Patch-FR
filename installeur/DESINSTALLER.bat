@echo off
chcp 65001 >nul
title Am I Nima - Traduction française - Désinstallation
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
echo  Jeu trouvé : %DATA%
echo.
echo  Ferme le jeu, puis appuie sur une touche pour restaurer
echo  les fichiers d'origine.
echo.
pause
echo.
"%~dp0outils\vfpatch.exe" uninstall "%DATA%" "%~dp0outils\vf.patch"
echo.
pause
