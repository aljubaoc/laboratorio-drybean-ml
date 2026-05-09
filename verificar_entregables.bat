@echo off
echo ================================================================================
echo VERIFICACION FINAL DE ENTREGABLES - LABORATORIO DRY BEAN
echo ================================================================================
echo.

echo [1] Archivos principales en raiz:
echo --------------------------------
dir *.md *.txt /b 2>nul
echo.

echo [2] Codigo fuente:
echo ------------------
dir src /b
echo.

echo [3] Modelos entrenados:
echo -----------------------
dir outputs\models /b
echo.

echo [4] Reportes y graficos:
echo ------------------------
dir outputs\reports /b
echo.

echo [5] Historial Git:
echo ------------------
git log --oneline
echo.

echo ================================================================================
echo VERIFICACION COMPLETADA
echo ================================================================================
pause