#include "../include/system_info.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/sysinfo.h>
#include <sys/utsname.h>
#include <sys/statvfs.h>
#include <dirent.h>
#include <unistd.h>
#include <ifaddrs.h>
#include <arpa/inet.h>

void get_cpu_live(double *usage) {
    long double a[4], b[4];
    FILE *fp = fopen("/proc/stat", "r");
    if (!fp) { *usage = 0.0; return; }
    if (fscanf(fp, "%*s %Lf %Lf %Lf %Lf", &a[0], &a[1], &a[2], &a[3]) == 0) { fclose(fp); *usage = 0.0; return; }
    fclose(fp);
    
    usleep(200000); // Échantillonnage court de 200ms pour le calcul en direct
    
    fp = fopen("/proc/stat", "r");
    if (!fp) { *usage = 0.0; return; }
    if (fscanf(fp, "%*s %Lf %Lf %Lf %Lf", &b[0], &b[1], &b[2], &b[3]) == 0) { fclose(fp); *usage = 0.0; return; }
    fclose(fp);

    long double load = (b[0]+b[1]+b[2]) - (a[0]+a[1]+a[2]);
    long double total = (b[0]+b[1]+b[2]+b[3]) - (a[0]+a[1]+a[2]+a[3]);
    if (total == 0) *usage = 0.0;
    else *usage = (load / total) * 100.0;
}

void collect_metrics(SysMetrics *metrics) {
    struct sysinfo s_info;
    struct utsname u_info;
    struct statvfs d_info;

    // Récupération de la RAM, de l'Uptime et du Load Average via sysinfo()
    if (sysinfo(&s_info) == 0) {
        metrics->total_ram = s_info.totalram / 1024 / 1024;
        metrics->free_ram = s_info.freeram / 1024 / 1024;
        metrics->ram_usage = ((double)(s_info.totalram - s_info.freeram) / s_info.totalram) * 100.0;
        metrics->uptime = s_info.uptime;
        metrics->load_avg[0] = (double)s_info.loads[0] / 65536.0;
        metrics->load_avg[1] = (double)s_info.loads[1] / 65536.0;
        metrics->load_avg[2] = (double)s_info.loads[2] / 65536.0;
    }

    // Récupération de l'architecture et de l'OS via uname()
    if (uname(&u_info) == 0) {
        strncpy(metrics->arch, u_info.machine, sizeof(metrics->arch) - 1);
        strncpy(metrics->os_version, u_info.sysname, sizeof(metrics->os_version) - 1);
    }
    gethostname(metrics->hostname, sizeof(metrics->hostname) - 1);

    // Récupération de l'espace disque via statvfs()
    if (statvfs("/", &d_info) == 0) {
        metrics->disk_total = (double)(d_info.f_blocks * d_info.f_frsize) / 1024 / 1024 / 1024;
        metrics->disk_free = (double)(d_info.f_bavail * d_info.f_frsize) / 1024 / 1024 / 1024;
    }

    // Comptage des processus actifs via le dossier /proc
    int procs = 0;
    DIR *dir = opendir("/proc");
    if (dir) {
        struct dirent *de;
        while ((de = readdir(dir))) {
            if (de->d_name[0] >= '0' && de->d_name[0] <= '9') procs++;
        }
        closedir(dir);
    }
    metrics->proc_count = procs;

    // Récupération de l'adresse IP locale (non-lo)
    strncpy(metrics->ip_addr, "127.0.0.1", sizeof(metrics->ip_addr));
    struct ifaddrs *ifaddr, *ifa;
    if (getifaddrs(&ifaddr) == 0) {
        for (ifa = ifaddr; ifa != NULL; ifa = ifa->ifa_next) {
            if (ifa->ifa_addr && ifa->ifa_addr->sa_family == AF_INET) {
                if (strcmp(ifa->ifa_name, "lo") != 0) {
                    inet_ntop(AF_INET, &(((struct sockaddr_in *)ifa->ifa_addr)->sin_addr), metrics->ip_addr, sizeof(metrics->ip_addr));
                    break;
                }
            }
        }
        freeifaddrs(ifaddr);
    }

    // Calcul du CPU en direct
    get_cpu_live(&metrics->cpu_usage);
}
