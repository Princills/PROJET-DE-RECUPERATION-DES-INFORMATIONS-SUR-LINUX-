#!/bin/bash
# Script de collecte des métriques système

get_cpu_usage() {
    top -bn1 | grep "Cpu(s)" | sed "s/.*, *\([0-9.]*\)%* id.*/\1/" | awk '{print 100 - $1}'
}

get_ram_info() {
    # Format: Total Available Used %Util
    free -m | awk 'NR==2{printf "%d %d %d %.2f", $2, $7, $3, ($3/$2)*100}'
}

get_disk_info() {
    # Format: Total Free %Util
    df -h / | awk 'NR==2{printf "%s %s %s", $2, $4, $5}'
}

get_system_info() {
    local arch=$(uname -m)
    local proc_count=$(ps -ax | wc -l)
    local pkgs=$(dpkg-query -l | wc -l 2>/dev/null || echo "N/A")
    local ip_addr=$(ip route get 1.1.1.1 2>/dev/null | awk '{print $7}' || hostname -I | awk '{print $1}')
    local hostname=$(hostname)
    local os_version=$(lsb_release -ds 2>/dev/null || cat /etc/os-release | grep PRETTY_NAME | cut -d'"' -f2)
    local load_avg=$(uptime | awk -F'load average:' '{print $2}' | sed 's/,//g' | xargs)
    local uptime_str=$(uptime -p)

    echo "ARCH=\"$arch\""
    echo "PROCS=\"$proc_count\""
    echo "PKGS=\"$pkgs\""
    echo "IP=\"$ip_addr\""
    echo "HOSTNAME=\"$hostname\""
    echo "OS=\"$os_version\""
    echo "LOAD=\"$load_avg\""
    echo "UPTIME=\"$uptime_str\""
}
