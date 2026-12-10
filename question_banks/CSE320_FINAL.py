"""CSE 320 final exam questions."""

questions = {
    "File I/O": {
    'File I/O: input.txt contains "abcdef". What are x and y after this code?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nchar x, y;\nread(a, &x, 1);\nread(b, &y, 1);\n```': {
        'answer': 'x = a; y = b.',
        'explanation': 'dup2 makes b share the open-file entry and offset with a. The first read advances the shared offset before the second read.',
        'source': 'io_lab/116842167_assignment.c, fd1/fd2 setup and run_stages; 10. Files and IO.pptx slides 11, 20; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: input.txt contains "abcdef". What are x, y, and z after this code?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = open("input.txt", O_RDONLY);\nchar x, y, z;\nread(a, &x, 1);\nread(b, &y, 1);\nread(a, &z, 1);\n```': {
        'answer': 'x = a; y = a; z = b.',
        'explanation': 'The two open calls create separate open-file entries and offsets. Reading b does not advance a.',
        'source': 'io_lab/116842167_assignment.c, independent fd1/fd3 open calls; 10. Files and IO.pptx slide 9; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: input.txt contains "abcdef". What is c in the parent after this code?\n```c\nint fd = open("input.txt", O_RDONLY);\nchar c;\nif (fork() == 0) {\n    read(fd, &c, 1);\n    _exit(0);\n}\nwait(NULL);\nread(fd, &c, 1);\n```': {
        'answer': 'b.',
        'explanation': 'The child reads a first. The forked processes share the open-file position, and wait orders the parent read after the child read.',
        'source': 'io_lab/116842167_assignment.c, fork/waitpid and child then parent run_stages; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: input.txt contains "abcdefghi". What is the final value of c?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nchar c;\nread(a, &c, 1);\nlseek(b, 3, SEEK_CUR);\nread(a, &c, 1);\n```': {
        'answer': 'e.',
        'explanation': 'The first read leaves the shared offset at 1. Seeking through b moves it to 4, where the next read gets e.',
        'source': 'io_lab/116842167_assignment.c, fd1/fd2 alias, seek_by, and reads in run_stages; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: input.txt contains "abcdefgh". What is the final value of c?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nchar c, skipped[3];\nread(a, &c, 1);\nread(b, skipped, 3);\nread(a, &c, 1);\n```': {
        'answer': 'e.',
        'explanation': 'The block read consumes bcd through the shared position. The final read takes e.',
        'source': 'io_lab/116842167_assignment.c, run_stages block read into skipped; 10. Files and IO.pptx slide 11; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: What are c and the final contents of out.txt?\n```c\nint fd = open("out.txt", O_RDWR | O_CREAT | O_TRUNC, 0644);\nchar c;\nwrite(fd, "AB", 2);\nlseek(fd, -1, SEEK_CUR);\nread(fd, &c, 1);\n```': {
        'answer': 'c = B; out.txt contains AB.',
        'explanation': 'Writing AB leaves the offset at 2. Seeking back one points to B. Reading does not alter the file.',
        'source': 'io_lab/116842167_assignment.c, stage 3 write, seek back, and reread; 10. Files and IO.pptx slides 11–12; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: input.txt contains "abc". What does the final read do?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nchar c;\nclose(a);\nread(b, &c, 1);\n```': {
        'answer': 'It reads a into c.',
        'explanation': 'Closing a removes one descriptor reference. b remains open and its shared file position is still 0.',
        'source': 'io_lab/116842167_assignment.c, fd2 = dup2(fd1, 10) and separate final closes; 10. Files and IO.pptx slides 10, 20; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: What does out.txt contain after this code?\n```c\nint fd = open("out.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);\nif (fork() == 0) {\n    write(fd, "C", 1);\n    _exit(0);\n}\nwait(NULL);\nwrite(fd, "P", 1);\n```': {
        'answer': 'CP.',
        'explanation': 'The child writes C and advances the shared output position. The parent waits, then writes P at offset 1.',
        'source': 'io_lab/116842167_assignment.c, output opened before fork and child/parent run_stages ordered by waitpid; 10. Files and IO.pptx slide 12; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: input.txt contains "abcdefghij". What are x, y, and z?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nint c = open("input.txt", O_RDONLY);\nchar x, y, z;\nread(a, &x, 1);\nlseek(b, 2, SEEK_CUR);\nread(b, &y, 1);\nread(c, &z, 1);\n```': {
        'answer': 'x = a; y = d; z = a.',
        'explanation': 'a and b share an offset. The first read leaves it at 1, the seek moves it to 3, and b reads d. The separate c remains at offset 0.',
        'source': 'io_lab/116842167_assignment.c, fd1/fd2 alias and independent fd3; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: input.txt contains "abc". What are n1 and n2?\n```c\nint fd = open("input.txt", O_RDONLY);\nchar buf[5];\nssize_t n1 = read(fd, buf, sizeof(buf));\nssize_t n2 = read(fd, buf, sizeof(buf));\n```': {
        'answer': 'n1 = 3; n2 = 0.',
        'explanation': 'The first read returns the three available bytes. The second read starts at EOF. This tests the lab’s required read counts; the Dec 3 transcript does not name short reads.',
        'source': '10. Files and IO.pptx slides 11, 14; io_lab/116842167_assignment.c, read_byte and READ_BLOCK count checks.',
    },
    },
}
