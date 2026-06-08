CC=gcc
CFLAGS=-Iinclude -Wall -Wextra
LIBS=-lncurses

SRC=src/main.c src/system_info.c src/dashboard.c src/report.c
OBJ=$(SRC:.c=.o)
EXEC=c-monitor

all: $(EXEC)

$(EXEC): $(OBJ)
	$(CC) -o $@ $^ $(LIBS)

%.o: %.c
	$(CC) -o $@ -c $< $(CFLAGS)

clean:
	rm -rf src/*.o $(EXEC) reports/*.txt reports/*.csv
