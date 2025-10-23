@echo off
REM 🚀 Script de Déploiement Automatisé - CinéMatch (Windows)
REM Usage: scripts\deploy.bat [test|build|run|push|all]

setlocal enabledelayedexpansion

REM Colors (Windows 10+)
set "GREEN=[92m"
set "BLUE=[94m"
set "RED=[91m"
set "YELLOW=[93m"
set "NC=[0m"

goto :main

:print_info
echo %BLUE%ℹ️  %~1%NC%
exit /b

:print_success
echo %GREEN%✅ %~1%NC%
exit /b

:print_error
echo %RED%❌ %~1%NC%
exit /b

:print_warning
echo %YELLOW%⚠️  %~1%NC%
exit /b

:check_prerequisites
call :print_info "Vérification des prérequis..."

where docker >nul 2>&1
if errorlevel 1 (
    call :print_error "Docker n'est pas installé!"
    exit /b 1
)

where docker-compose >nul 2>&1
if errorlevel 1 (
    call :print_error "Docker Compose n'est pas installé!"
    exit /b 1
)

if not exist ".env" (
    call :print_error "Fichier .env manquant!"
    exit /b 1
)

if not exist "movies.csv" (
    call :print_warning "movies.csv manquant - certaines fonctionnalités ne marcheront pas"
)

call :print_success "Prérequis OK"
exit /b 0

:test_local
call :print_info "Test de l'application en local..."

if exist "test_assistant.py" (
    python test_assistant.py
    if errorlevel 1 (
        call :print_error "Tests échoués"
        exit /b 1
    )
    call :print_success "Tests passés"
) else (
    call :print_warning "test_assistant.py non trouvé - skip tests"
)
exit /b 0

:build_docker
call :print_info "Build de l'image Docker..."
docker build -t cinematch:latest .
if errorlevel 1 (
    call :print_error "Build échoué"
    exit /b 1
)
call :print_success "Image construite: cinematch:latest"
exit /b 0

:run_docker
call :print_info "Lancement du container Docker..."
docker-compose up -d
if errorlevel 1 (
    call :print_error "Démarrage échoué"
    exit /b 1
)
call :print_success "Container lancé sur http://localhost:8501"
call :print_info "Logs: docker-compose logs -f"
call :print_info "Stop: docker-compose down"
exit /b 0

:push_github
call :print_info "Push vers GitHub..."

where git >nul 2>&1
if errorlevel 1 (
    call :print_error "Git n'est pas installé!"
    exit /b 1
)

if not exist ".git" (
    call :print_error "Repository Git non initialisé!"
    call :print_info "Exécutez: git init && git remote add origin <URL>"
    exit /b 1
)

call :print_info "Git status:"
git status --short

set /p confirm="Voulez-vous commiter et pusher? (y/N): "
if /i "%confirm%"=="y" (
    set /p commit_msg="Message de commit: "
    git add .
    git commit -m "!commit_msg!"
    git push
    call :print_success "Code pushé vers GitHub"
) else (
    call :print_warning "Push annulé"
)
exit /b 0

:deploy_streamlit
call :print_info "Déploiement Streamlit Cloud..."
call :print_warning "Cette étape est manuelle:"
echo.
echo 1. Aller sur: https://share.streamlit.io
echo 2. Sign in avec GitHub
echo 3. New app ^> Sélectionner votre repo
echo 4. Main file: app.py
echo 5. Configurer les secrets (GROQ_API_KEY, TMDB_API_KEY)
echo 6. Deploy!
echo.
pause
call :print_success "Déploiement terminé"
exit /b 0

:main
echo %BLUE%
echo ╔════════════════════════════════════════╗
echo ║  🎬 CinéMatch - Script de Déploiement ║
echo ╚════════════════════════════════════════╝
echo %NC%

set "command=%~1"

if "%command%"=="test" (
    call :check_prerequisites || exit /b 1
    call :test_local || exit /b 1
) else if "%command%"=="build" (
    call :check_prerequisites || exit /b 1
    call :build_docker || exit /b 1
) else if "%command%"=="run" (
    call :check_prerequisites || exit /b 1
    call :run_docker || exit /b 1
) else if "%command%"=="push" (
    call :push_github || exit /b 1
) else if "%command%"=="deploy" (
    call :deploy_streamlit || exit /b 1
) else if "%command%"=="all" (
    call :check_prerequisites || exit /b 1
    call :test_local || exit /b 1
    call :build_docker || exit /b 1
    call :run_docker || exit /b 1
    echo.
    call :print_success "Déploiement local complet!"
    call :print_info "Pour déployer en production, exécutez: scripts\deploy.bat push"
) else (
    echo Usage: %~nx0 {test^|build^|run^|push^|deploy^|all}
    echo.
    echo Commandes:
    echo   test    - Exécuter les tests
    echo   build   - Build l'image Docker
    echo   run     - Lancer le container
    echo   push    - Push vers GitHub
    echo   deploy  - Guide déploiement Streamlit Cloud
    echo   all     - Test + Build + Run
    exit /b 1
)

exit /b 0
