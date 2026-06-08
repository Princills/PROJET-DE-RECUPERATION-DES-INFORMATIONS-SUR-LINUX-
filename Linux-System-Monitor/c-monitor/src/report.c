#include "../include/report.h"
#include <stdio.h>
#include <time.h>

void generate_txt_report(const SysMetrics *metrics) {
    char filename[64];
    sprintf(filename, "reports/report_%ld.txt", time(NULL));
    FILE *f = fopen(filename, "w");
    if (!f) return;

    fprintf(f, "========================================\n");
    fprintf(f, "       RAPPORT AUTOMATIQUE SYSTÈME (C)   \n");
    fprintf(f, "========================================\n");
    fprintf(f, "Hôte            : %s\n", metrics->hostname);
    fprintf(f, "OS Kernel       : %s\n", metrics->os_version);
    fprintf(f, "CPU Live Usage  : %.2f%%\n", metrics->cpu_usage);
    fprintf(f, "RAM Usage       : %.2f%% (%ld MB dispo / %ld MB total)\n", metrics->ram_usage, metrics->free_ram, metrics->total_ram);
    fprintf(f, "Disque (/)      : %.2f GB libres sur %.2f GB\n", metrics->disk_free, metrics->disk_total);
    fprintf(f, "Processus       : %d\n", metrics->proc_count);
    fprintf(f, "Adresse IP      : %s\n", metrics->ip_addr);
    
    fclose(f);
}

void generate_csv_report(const SysMetrics *metrics) {
    char filename[64];
    sprintf(filename, "reports/report_%ld.csv", time(NULL));
    FILE *f = fopen(filename, "w");
    if (!f) return;

    fprintf(f, "Timestamp,Hostname,CPU_Usage,RAM_Usage,Disk_Free_GB,Processes\n");
    fprintf(f, "%ld,%s,%.2f,%.2f,%.2f,%d\n", time(NULL), metrics->hostname, metrics->cpu_usage, metrics->ram_usage, metrics->disk_free, metrics->proc_count);
    
    fclose(f);
}
