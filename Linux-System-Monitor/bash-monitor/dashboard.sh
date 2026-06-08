#!/bin/bash
# Dashboard interactif en mode console

source ./getinfo.sh

# Couleurs ANSI
RESET="\033[0m"
BOLD="\033[1m"
GREEN="\033[32m"
YELLOW="\033[33m"
RED="\033[31m"
CYAN="\033[36m"

draw_bar() {
    local percentage=${1%.*}
    local width=30
    local filled=$(( percentage * width / 100 ))
    local empty=$(( width - filled ))
    
    local color=$GREEN
    if [ $percentage -gt 80 ]; then color=$RED; elif [ $percentage -gt 60 ]; then color=$YELLOW; fi
    
    printf " ["
    printf "${color}"
    for ((i=0; i<filled; i++)); do printf "■"; done
    printf "${RESET}"
    for ((i=0; i<empty; i++)); do printf " "; done
    printf "] %d%%" "$percentage"
}

clear
while true; do
    tput cup 0 0
    eval $(get_system_info)
    read ram_total ram_avail ram_used ram_pct <<< $(get_ram_info)
    read disk_total disk_free disk_pct <<< $(get_disk_info)
    cpu_pct=$(get_cpu_usage)

    echo -e "${CYAN}${BOLD}=== LINUX SYSTEM MONITORING DASHBOARD ===${RESET}"
    echo -e "Hôte: ${BOLD}$HOSTNAME${RESET} | OS: $OS ($ARCH)"
    echo -e "Uptime: $UPTIME | Charge: $LOAD"
    echo "--------------------------------------------------------"
    
    printf "%-15s" "Utilisation CPU:"
    draw_bar "$cpu_pct"
    echo ""

    printf "%-15s" "Mémoire RAM:"
    draw_bar "$ram_pct"
    printf " (%dMB / %dMB Libres)\n" "$ram_avail" "$ram_total"

    printf "%-15s" "Disque (/):"
    draw_bar "${disk_pct%?}"
    printf " (%s Libres / %s)\n" "$disk_free" "$disk_total"
    
    echo "--------------------------------------------------------"
    echo -e "Processus Actifs: ${BOLD}$PROCS${RESET} | Paquets Installés: ${BOLD}$PKGS${RESET}"
    echo -e "Adresse IP Réseau: ${GREEN}$IP${RESET}"
    echo "--------------------------------------------------------"
    echo "Appuyez sur [CTRL+C] pour quitter. Actualisation: 2s"
    sleep 2
done
