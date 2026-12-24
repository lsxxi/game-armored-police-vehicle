@echo off
rem Godot 4.7: once GODOT degiskeni, sonra PATH, sonra ust klasordeki tools aranir.
set "G=%GODOT%"
if not defined G for %%I in (godot.exe) do set "G=%%~$PATH:I"
if not defined G if exist "%~dp0..\..\tools\Godot_v4.7.2-stable_win64.exe" set "G=%~dp0..\..\tools\Godot_v4.7.2-stable_win64.exe"
if not defined G (
  echo Godot 4.7 bulunamadi. https://godotengine.org/download adresinden indirin,
  echo sonra project.godot dosyasini Godot ile acip F5 tusuna basin.
  pause
  exit /b 1
)
start "" "%G%" --path "%~dp0."
