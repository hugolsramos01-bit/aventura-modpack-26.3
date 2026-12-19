@echo off
setlocal
cd /d "%~dp0"
echo Aventura public.9 - montagem local do cliente e servidor
echo.
echo Os arquivos serao baixados das fontes indicadas e conferidos por hash.
echo Este processo nao modifica instancias nem mundos existentes.
echo.
where py >nul 2>&1
if not errorlevel 1 (
    set "PYTHON_COMMAND=py -3"
) else (
    where python >nul 2>&1
    if errorlevel 1 goto missing_python
    set "PYTHON_COMMAND=python"
)
%PYTHON_COMMAND% "%~dp0build_local_distributions.py"
if errorlevel 1 goto failed
echo.
echo Pronto! Os ZIPs estao em dist\local-assembled.
echo Leia as instrucoes no README antes de importar ou iniciar o servidor.
echo Nao redistribua os ZIPs sem conferir as licencas dos componentes.
pause
exit /b 0

:missing_python
echo Python 3 nao foi encontrado. Instale-o pelo site oficial python.org e tente novamente.
goto failed

:failed
echo.
echo Nao foi possivel concluir. Confira a mensagem acima e a conexao de internet.
echo Se os ZIPs ja existirem, mova-os ou escolha outra pasta com --output.
pause
exit /b 1
