#include <stdio.h>
#include <string.h>

int main(int argc, char **argv){
    char secret[] = "opensesame";
    if (argc < 2) {
        printf("Usage: %s <pass>\n", argv[0]);
        return 1;
    }
    if (strcmp(argv[1], secret) == 0) {
        printf("flag{reverse_me_if_needed}\n");
    } else {
        printf("Nope!\n");
    }
    return 0;
}
