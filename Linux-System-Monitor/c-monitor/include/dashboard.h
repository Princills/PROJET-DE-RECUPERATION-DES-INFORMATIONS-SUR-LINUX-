#ifndef DASHBOARD_H
#define DASHBOARD_H
#include "system_info.h"

void init_dashboard();
void update_dashboard(const SysMetrics *metrics);
void close_dashboard();

#endif
