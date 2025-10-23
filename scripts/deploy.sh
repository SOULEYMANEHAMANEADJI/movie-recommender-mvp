#!/bin/bash

# 🚀 Script de Déploiement Automatisé - CinéMatch
# Usage: ./scripts/deploy.sh [test|build|push|all]

set -e  # Exit on error

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Check prerequisites
check_prerequisites() {
    print_info "Vérification des prérequis..."

    if ! command -v docker &> /dev/null; then
        print_error "Docker n'est pas installé!"
        exit 1
    fi

    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose n'est pas installé!"
        exit 1
    fi

    if [ ! -f ".env" ]; then
        print_error "Fichier .env manquant!"
        exit 1
    fi

    if [ ! -f "movies.csv" ]; then
        print_warning "movies.csv manquant - certaines fonctionnalités ne marcheront pas"
    fi

    print_success "Prérequis OK"
}

# Test application locally
test_local() {
    print_info "Test de l'application en local..."

    if [ -f "test_assistant.py" ]; then
        python test_assistant.py
        print_success "Tests passés"
    else
        print_warning "test_assistant.py non trouvé - skip tests"
    fi
}

# Build Docker image
build_docker() {
    print_info "Build de l'image Docker..."
    docker build -t cinematch:latest .
    print_success "Image construite: cinematch:latest"
}

# Run Docker container
run_docker() {
    print_info "Lancement du container Docker..."
    docker-compose up -d
    print_success "Container lancé sur http://localhost:8501"
    print_info "Logs: docker-compose logs -f"
    print_info "Stop: docker-compose down"
}

# Push to GitHub
push_github() {
    print_info "Push vers GitHub..."

    if ! command -v git &> /dev/null; then
        print_error "Git n'est pas installé!"
        exit 1
    fi

    # Check if git repo initialized
    if [ ! -d ".git" ]; then
        print_error "Repository Git non initialisé!"
        print_info "Exécutez: git init && git remote add origin <URL>"
        exit 1
    fi

    # Status
    print_info "Git status:"
    git status --short

    # Confirm
    read -p "Voulez-vous commiter et pusher? (y/N) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "Message de commit: " commit_msg
        git add .
        git commit -m "$commit_msg"
        git push
        print_success "Code pushé vers GitHub"
    else
        print_warning "Push annulé"
    fi
}

# Deploy to Streamlit Cloud
deploy_streamlit() {
    print_info "Déploiement Streamlit Cloud..."
    print_warning "Cette étape est manuelle:"
    echo ""
    echo "1. Aller sur: https://share.streamlit.io"
    echo "2. Sign in avec GitHub"
    echo "3. New app > Sélectionner votre repo"
    echo "4. Main file: app.py"
    echo "5. Configurer les secrets (GROQ_API_KEY, TMDB_API_KEY)"
    echo "6. Deploy!"
    echo ""
    read -p "Appuyez sur Entrée quand terminé..."
    print_success "Déploiement terminé"
}

# Main script
main() {
    echo -e "${BLUE}"
    echo "╔════════════════════════════════════════╗"
    echo "║  🎬 CinéMatch - Script de Déploiement ║"
    echo "╚════════════════════════════════════════╝"
    echo -e "${NC}"

    case "$1" in
        test)
            check_prerequisites
            test_local
            ;;
        build)
            check_prerequisites
            build_docker
            ;;
        run)
            check_prerequisites
            run_docker
            ;;
        push)
            push_github
            ;;
        deploy)
            deploy_streamlit
            ;;
        all)
            check_prerequisites
            test_local
            build_docker
            run_docker
            echo ""
            print_success "Déploiement local complet!"
            print_info "Pour déployer en production, exécutez: ./scripts/deploy.sh push"
            ;;
        *)
            echo "Usage: $0 {test|build|run|push|deploy|all}"
            echo ""
            echo "Commandes:"
            echo "  test    - Exécuter les tests"
            echo "  build   - Build l'image Docker"
            echo "  run     - Lancer le container"
            echo "  push    - Push vers GitHub"
            echo "  deploy  - Guide déploiement Streamlit Cloud"
            echo "  all     - Test + Build + Run"
            exit 1
            ;;
    esac
}

main "$@"
