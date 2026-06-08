#include "../include/system_info.h"
#include "../include/dashboard.h"
#include "../include/report.h"
#include <unistd.h>
#include <ncurses.h>

int main() {
    SysMetrics metrics;
    
    init_dashboard();
    
    nodelay(stdscr, TRUE);
    keypad(stdscr, TRUE);

    int running = 1;
    int tick_count = 0;

    while (running) {
        collect_metrics(&metrics);
        update_dashboard(&metrics);
        
        if (tick_count % 10 == 0) {
            generate_txt_report(&metrics);
            generate_csv_report(&metrics);
        }
        
        // Gestion propre de l'arrêt utilisateur
        int ch = getch();
        if (ch == 'q' || ch == 'Q') {
            running = 0;
        }
        
        sleep(2);
        tick_count++;
    }

    close_dashboard();
    return 0;
}
