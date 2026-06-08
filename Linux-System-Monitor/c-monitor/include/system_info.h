#ifndef SYSTEM_INFO_H
#define SYSTEM_INFO_H

typedef struct {
    double cpu_usage;
    unsigned long total_ram;
    unsigned long free_ram;
    double ram_usage;
    double disk_total;
    double disk_free;
    char arch[32];
    int proc_count;
    char ip_addr[48];
    char hostname[64];
    char os_version[128];
    double load_avg[3];
    unsigned long uptime;
} SysMetrics;

void collect_metrics(SysMetrics *metrics);

#endif
