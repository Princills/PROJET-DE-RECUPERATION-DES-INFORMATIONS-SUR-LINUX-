#ifndef REPORT_H
#define REPORT_H
#include "system_info.h"

void generate_txt_report(const SysMetrics *metrics);
void generate_csv_report(const SysMetrics *metrics);

#endif
