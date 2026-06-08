#include "../include/dashboard.h"
#include <ncurses.h>
#include <unistd.h>

void init_dashboard() {
    initscr();
    noecho();
    curs_set(0);
    start_color();
    
    // Définition des palettes de couleurs
    init_pair(1, COLOR_CYAN, COLOR_BLACK);
    init_pair(2, COLOR_GREEN, COLOR_BLACK);
    init_pair(3, COLOR_YELLOW, COLOR_BLACK);
    init_pair(4, COLOR_RED, COLOR_BLACK);
}

void draw_progress_bar(WINDOW *win, int y, int x, int width, double pct) {
    mvwprintw(win, y, x, "[");
    int filled = (int)((pct / 100.0) * (width - 8));
    
    // Changement dynamique de couleur de la barre selon la charge
    if (pct > 85.0) wattron(win, COLOR_PAIR(4));
    else if (pct > 60.0) wattron(win, COLOR_PAIR(3));
    else wattron(win, COLOR_PAIR(2));
    
    for (int i = 0; i < filled; i++) wprintw(win, "|");
    
    if (pct > 85.0) wattroff(win, COLOR_PAIR(4));
    else if (pct > 60.0) wattroff(win, COLOR_PAIR(3));
    else wattroff(win, COLOR_PAIR(2));
    
    for (int i = filled; i < (width - 8); i++) wprintw(win, " ");
    wprintw(win, "] %3.1f%%", pct);
}

void update_dashboard(const SysMetrics *metrics) {
    clear();
    
    // En-tête principal
    attron(COLOR_PAIR(1) | A_BOLD);
    mvprintw(0, 1, "ENTRAINEMENT DE MONITORING SYSTEME [LANGAGE C]");
    attroff(COLOR_PAIR(1) | A_BOLD);

    mvprintw(2, 2, "Nom d'hote : %s", metrics->hostname);
    mvprintw(3, 2, "Noyau OS   : %s (%s)", metrics->os_version, metrics->arch);
    mvprintw(4, 2, "Uptime     : %ld secondes | Load Average : %.2f, %.2f, %.2f", 
             metrics->uptime, metrics->load_avg[0], metrics->load_avg[1], metrics->load_avg[2]);

    // Bloc d'affichage de la Charge CPU
    WINDOW *cpu_win = newwin(3, 65, 6, 2);
    box(cpu_win, 0, 0);
    mvwprintw(cpu_win, 0, 2, " Utilisation CPU en temps réel ");
    draw_progress_bar(cpu_win, 1, 2, 60, metrics->cpu_usage);
    wrefresh(cpu_win);

    // Bloc d'affichage de la Mémoire RAM
    WINDOW *ram_win = newwin(4, 65, 10, 2);
    box(ram_win, 0, 0);
    mvwprintw(ram_win, 0, 2, " État de la Mémoire Vive RAM ");
    draw_progress_bar(ram_win, 1, 2, 60, metrics->ram_usage);
    mvwprintw(ram_win, 2, 2, "Disponible : %ld Mo libres sur un total de %ld Mo", metrics->free_ram, metrics->total_ram);
    wrefresh(ram_win);

    // Section réseau et stockage bas de page
    mvprintw(15, 2, "Stockage Disque (/) : Total %.2f Go | Espace libre : %.2f Go", metrics->disk_total, metrics->disk_free);
    mvprintw(16, 2, "Adresse Réseau IP   : %s", metrics->ip_addr);
    mvprintw(17, 2, "Processus Actifs    : %d", metrics->proc_count);

    mvprintw(19, 2, "Contrôle : Appuyez sur [Q] pour quitter le programme d'analyse.");
    refresh();
}

void close_dashboard() {
    endwin();
}
