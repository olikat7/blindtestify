@echo off
rem Publie les modifications sur GitHub (le site en ligne se met a jour en 1 a 2 minutes)
cd /d "%~dp0"
set "PATH=%PATH%;C:\Program Files\Git\cmd"
git add -A
git diff --cached --quiet && (echo Rien de nouveau a publier.) || (git commit -m "Mise a jour de Blindtestify" && git push)
echo.
echo Site : https://olikat7.github.io/blindtestify/
pause
