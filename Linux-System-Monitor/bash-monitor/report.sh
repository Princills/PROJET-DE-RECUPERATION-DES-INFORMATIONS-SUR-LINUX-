#!/bin/bash
# Générateur de rapports CSV et TXT

source ./getinfo.sh

TIMESTAMP=$(date '+%Y%m%d_%H%M%S')
REPORT_TXT="reports/report_$TIMESTAMP.txt"
REPORT_CSV="reports/report_$TIMESTAMP.csv"

eval $(get_system_info)
read ram_total ram_avail ram_used ram_pct <<< $(get_ram_info)
read disk_total disk_free disk_pct <<< $(get_disk_info)
cpu_pct=$(get_cpu_usage)

# Génération TXT
{
    echo "=== RAPPORT SYSTÈME LINUX - $(date) ==="
    echo "Machine: $HOSTNAME ($OS)"
    echo "Architecture: $ARCH"
    echo "Uptime: $UPTIME"
    echo "Charge système: $LOAD"
    echo "----------------------------------------"
    echo "CPU Usage: $cpu_pct %"
    echo "RAM: Total=${ram_total}MB, Utilisé=${ram_used}MB, Libre=${ram_avail}MB"
    echo "Disque: Total=$disk_total, Libre=$disk_free, Utilisation=$disk_pct"
    echo "Réseau (IP): $IP"
    echo "Processus en cours: $PROCS"
    echo "Paquets installés: $PKGS"
} > "$REPORT_TXT"

# Génération CSV
echo "Timestamp,Hostname,OS,CPU_Pct,RAM_Total_MB,RAM_Used_MB,Disk_Util,Procs" > "$REPORT_CSV"
echo "$TIMESTAMP,$HOSTNAME,$ARCH,$cpu_pct,$ram_total,$ram_used,$disk_pct,$PROCS" >> "$REPORT_CSV"

echo "Rapports générés avec succès :"
echo " - $REPORT_TXT"
echo " - $REPORT_CSV"
