#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { const char *naam; int punten; } Klant;

__attribute__((noinline))
int bereken_korting(const Klant *klant, const char *code) {
    int korting = 0;
    if (klant->punten > 100) korting += 10;
    if (strcmp(code, "AP-2026") == 0) korting += 25;
    return korting;
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    Klant klant = { "Noor", atoi(argv[1]) };
    printf("%s krijgt %d%% korting\n", klant.naam, bereken_korting(&klant, argv[2]));
    return 0;
}
