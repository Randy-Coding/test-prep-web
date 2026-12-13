"""CSE 320 final exam questions."""

questions = {
    "File I/O": {
    'File I/O: input.txt contains "abcdef". What are x and y after this code?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nchar x, y;\nread(a, &x, 1);\nread(b, &y, 1);\n```': {
        'answer': 'x = a; y = b.',
        'explanation': 'dup2 makes b share the open-file entry and offset with a. The first read advances the shared offset before the second read.',
        'source': 'io_lab/116842167_assignment.c, fd1/fd2 setup and run_stages; 10. Files and IO.pptx slides 11, 20; transcripts/dec3_final.txt, File I.O. Lab 3 discussion.',
    },
    'File I/O: input.txt contains "abcdef". What are x, y, and z after this code?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = open("input.txt", O_RDONLY);\nchar x, y, z;\nread(a, &x, 1);\nread(b, &y, 1);\nread(a, &z, 1);\n```': {
        'answer': 'x = a; y = a; z = b.',
        'explanation': 'The two open calls create separate open-file entries and offsets. Reading b does not advance a.',
        'source': 'io_lab/116842167_assignment.c, independent fd1/fd3 open calls; 10. Files and IO.pptx slide 9; transcripts/dec3_final.txt, File I.O. Lab 3 discussion.',
    },
    'File I/O: input.txt contains "abcdef". What is c in the parent after this code?\n```c\nint fd = open("input.txt", O_RDONLY);\nchar c;\nif (fork() == 0) {\n    read(fd, &c, 1);\n    _exit(0);\n}\nwait(NULL);\nread(fd, &c, 1);\n```': {
        'answer': 'b.',
        'explanation': 'The child reads a first. The forked processes share the open-file position, and wait orders the parent read after the child read.',
        'source': 'io_lab/116842167_assignment.c, fork/waitpid and child then parent run_stages; transcripts/dec3_final.txt, File I.O. Lab 3 discussion.',
    },
    'File I/O: input.txt contains "abcdefghi". What is the final value of c?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nchar c;\nread(a, &c, 1);\nlseek(b, 3, SEEK_CUR);\nread(a, &c, 1);\n```': {
        'answer': 'e.',
        'explanation': 'The first read leaves the shared offset at 1. Seeking through b moves it to 4, where the next read gets e.',
        'source': 'io_lab/116842167_assignment.c, fd1/fd2 alias, seek_by, and reads in run_stages; transcripts/dec3_final.txt, File I.O. Lab 3 discussion.',
    },
    'File I/O: What are c and the final contents of out.txt?\n```c\nint fd = open("out.txt", O_RDWR | O_CREAT | O_TRUNC, 0644);\nchar c;\nwrite(fd, "AB", 2);\nlseek(fd, -1, SEEK_CUR);\nread(fd, &c, 1);\n```': {
        'answer': 'c = B; out.txt contains AB.',
        'explanation': 'Writing AB leaves the offset at 2. Seeking back one points to B. Reading does not alter the file.',
        'source': 'io_lab/116842167_assignment.c, stage 3 write, seek back, and reread; 10. Files and IO.pptx slides 11–12; transcripts/dec3_final.txt, File I.O. Lab 3 discussion.',
    },
    'File I/O: input.txt contains "abc". What does the final read do?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nchar c;\nclose(a);\nread(b, &c, 1);\n```': {
        'answer': 'It reads a into c.',
        'explanation': 'Closing a removes one descriptor reference. b remains open and its shared file position is still 0.',
        'source': 'io_lab/116842167_assignment.c, fd2 = dup2(fd1, 10) and separate final closes; 10. Files and IO.pptx slides 10, 20; transcripts/dec3_final.txt, File I.O. Lab 3 discussion.',
    },
    'File I/O: What does out.txt contain after this code?\n```c\nint fd = open("out.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);\nif (fork() == 0) {\n    write(fd, "C", 1);\n    _exit(0);\n}\nwait(NULL);\nwrite(fd, "P", 1);\n```': {
        'answer': 'CP.',
        'explanation': 'The child writes C and advances the shared output position. The parent waits, then writes P at offset 1.',
        'source': 'io_lab/116842167_assignment.c, output opened before fork and child/parent run_stages ordered by waitpid; 10. Files and IO.pptx slide 12; transcripts/dec3_final.txt, File I.O. Lab 3 discussion.',
    },
    'File I/O: input.txt contains "abc". What are n1 and n2?\n```c\nint fd = open("input.txt", O_RDONLY);\nchar buf[5];\nssize_t n1 = read(fd, buf, sizeof(buf));\nssize_t n2 = read(fd, buf, sizeof(buf));\n```': {
        'answer': 'n1 = 3; n2 = 0.',
        'explanation': 'The first read returns the three available bytes. The second read starts at EOF. This tests the lab’s required read counts; the Dec 3 transcript does not name short reads.',
        'source': '10. Files and IO.pptx slides 11, 14; io_lab/116842167_assignment.c, read_byte and READ_BLOCK count checks.',
    },
    'File I/O: a.txt contains "abc" and b.txt contains "XYZ". After dup2(a, b), which file do descriptors a and b refer to, and what are x and y?\n```c\nint a = open("a.txt", O_RDONLY);\nint b = open("b.txt", O_RDONLY);\nchar x, y;\ndup2(a, b);\nread(b, &x, 1);\nread(a, &y, 1);\n```': {
        'answer': 'Both descriptors refer to a.txt; x = a and y = b.',
        'explanation': 'dup2 replaces b’s descriptor-table entry with a’s. Both descriptors then share the a.txt open-file entry and offset. The former b.txt entry is no longer reached through b (10. Files and IO.pptx slides 19–20). The code changes Lab 3’s dup2 target from unused descriptor 10 to an occupied descriptor.',
        'source': '10. Files and IO.pptx slides 19–20; io_lab/116842167_assignment.c, main fd2 = dup2(fd1, 10).',
    },
    'File I/O: A first write returns 2 and the next write returns 3. What bytes does this loop place in out.txt?\n```c\nint fd = open("out.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);\nconst char *p = "hello";\nsize_t left = 5;\nwhile (left > 0) {\n    ssize_t n = write(fd, p, left);\n    p += n;\n    left -= n;\n}\n```': {
        'answer': 'hello.',
        'explanation': 'The first call writes he and moves p two bytes forward. The second writes llo. The loop handles a short count by updating both pointer and remaining length (10. Files and IO.pptx slides 12, 14; io_lab/116842167_assignment.c, write_bytes loop). The supplied short counts are an explicit hypothetical.',
        'source': '10. Files and IO.pptx slides 12, 14; io_lab/116842167_assignment.c, write_bytes.',
    },
    '⭐ File I/O: input.txt contains "abcdefghijkl". What bytes are written to out.txt? Assume each read and write transfers the requested count.\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nint c = open("input.txt", O_RDONLY);\nint out = open("out.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);\nchar x, skip[2];\nread(a, &x, 1); write(out, &x, 1);\nlseek(b, 2, SEEK_CUR);\nread(b, &x, 1); write(out, &x, 1);\nread(a, skip, 2);\nlseek(c, 5, SEEK_CUR);\nread(c, &x, 1); write(out, &x, 1);\n```': {
        'answer': 'adf.',
        'explanation': 'a reads a, moving the shared a/b offset to 1. b seeks to offset 3 and reads d. The skipped block advances that shared offset but is not written. c was opened separately, so its seek to 5 reads f. This combines Lab 3’s alias, independent open, seek, skipped block, and output stages with changed offsets and ordering (io_lab/116842167_assignment.c, main setup and run_stages).\n\nJustification:\nSlides: 10. Files and IO.pptx slides 9, 11, 17–20\nStar: transcripts/dec3_final.txt: “Those five questions are going to look a lot like lab three.”',
        'source': 'io_lab/116842167_assignment.c, main setup and run_stages; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    '⭐ File I/O: input.txt contains "abcdefghijklmnop". What does out.txt contain when both processes finish? Assume all calls succeed.\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nint c = open("input.txt", O_RDONLY);\nint out = open("out.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);\nchar x;\nif (fork() == 0) {\n    read(a, &x, 1); write(out, &x, 1);\n    lseek(b, 2, SEEK_CUR);\n    read(b, &x, 1); write(out, &x, 1);\n    lseek(c, 4, SEEK_CUR);\n    read(c, &x, 1); write(out, &x, 1);\n    _exit(0);\n}\nwait(NULL);\nread(a, &x, 1); write(out, &x, 1);\nlseek(b, 1, SEEK_CUR);\nread(b, &x, 1); write(out, &x, 1);\nlseek(c, 1, SEEK_CUR);\nread(c, &x, 1); write(out, &x, 1);\n```': {
        'answer': 'adeegg.',
        'explanation': 'The child writes a, d, e. Its reads leave the shared a/b offset at 4 and the independent c offset at 5. After wait, the parent reads e through a, seeks the shared offset to 6 and reads g through b, then seeks c to 6 and reads g. The output position is shared across fork, so these bytes append to the child’s three bytes. This changes Lab 3’s stage lengths and seeks while preserving its child-then-parent structure (io_lab/116842167_assignment.c, main and run_stages).\n\nJustification:\nSlides: 10. Files and IO.pptx slides 9, 11, 17–20\nStar: transcripts/dec3_final.txt: “Those five questions are going to look a lot like lab three.”',
        'source': 'io_lab/116842167_assignment.c, main fork/waitpid and run_stages; transcripts/dec3_final.txt, File I.O. Lab 3 discussion (priority star).',
    },
    'File I/O: input.txt contains "abc" and input and output name the same file. Does this code truncate the input?\n```c\nint in = open("input.txt", O_RDONLY);\nint out = open("input.txt", O_RDWR | O_CREAT, 0644);\nstruct stat a, b;\nfstat(in, &a); fstat(out, &b);\nif (a.st_dev == b.st_dev && a.st_ino == b.st_ino) {\n    close(out);\n    return 1;\n}\nftruncate(out, 0);\n```': {
        'answer': 'No. It returns before ftruncate.',
        'explanation': 'Both descriptors name the same file, so device and inode match. The condition closes out and returns before truncation. This is a shortened version of Lab 3’s input/output identity guard (io_lab/116842167_assignment.c, main fstat and ftruncate sequence; 10. Files and IO.pptx slide 15).',
        'source': 'io_lab/116842167_assignment.c, main fstat identity check before ftruncate; 10. Files and IO.pptx slide 15.',
    },
    '⭐ File I/O: input.txt contains "ab". What does out.txt contain?\n```c\nFILE *in = fopen("input.txt", "r");\nFILE *out = fopen("out.txt", "w");\nchar x, y;\nfscanf(in, "%c", &x);\nfscanf(in, "%c", &y);\nfputc(y, out);\nfputc(x, out);\nfclose(out);\n```': {
        'answer': 'ba.',
        'explanation': "The two formatted character reads take a then b from the stream. The output calls write them in reverse order, and fclose flushes the output stream. This uses standard I/O character operations in place of Lab 3’s read/write calls (10. Files and IO.pptx slides 23–26; planning-resources/topics/file_io_topic.txt, transcript note on read/scanf and puts/gets).\n\nJustification:\nSlides: 10. Files and IO.pptx slides 23–26\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “I might use puts and gets. It shouldn't matter. I think I operate one character at a time.”",
        'source': '10. Files and IO.pptx slides 23–26; planning-resources/topics/file_io_topic.txt, transcript note on character I/O (priority star).',
    },
    'File I/O: What is the final content of out.txt?\n```c\nint fd = open("out.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);\nwrite(fd, "ABC", 3);\nlseek(fd, -2, SEEK_CUR);\nwrite(fd, "Z", 1);\n```': {
        'answer': 'AZC.',
        'explanation': 'The first write leaves the offset at 3. Seeking back two moves it to 1, and the final write replaces B at that position without removing C (10. Files and IO.pptx slides 3, 12; io_lab/116842167_assignment.c, seek_by and stage 3 output write/seek). This changes the lab’s reread after seeking into a write.',
        'source': '10. Files and IO.pptx slides 3, 12; io_lab/116842167_assignment.c, seek_by and run_stages stage 3.',
    },
    'File I/O: At the indicated point, how many descriptor references point to the open-file entry for input.txt?\n```c\nint a = open("input.txt", O_RDONLY);\nint b = dup2(a, 10);\nif (fork() == 0) {\n    close(a);\n    /* indicated point in child */\n    _exit(0);\n}\n/* parent has not closed either descriptor */\n```': {
        'answer': 'Three: parent a, parent b, and child b.',
        'explanation': 'dup2 creates a second reference to the same open-file entry. fork copies both references to the child, giving four. The child closes a, leaving three at the indicated point (10. Files and IO.pptx slides 17–20; io_lab/116842167_assignment.c, setup, fork, and final closes). This isolates the reference-count consequence of Lab 3’s descriptor operations.',
        'source': '10. Files and IO.pptx slides 17–20; io_lab/116842167_assignment.c, main fd setup, fork, and closes.',
    },
    },
    "Threads": {
        '⭐ Threads: What does this program print?\n```c\nint x = 0;\nvoid *work(void *p) { x = 7; return NULL; }\nint main(void) {\n    pthread_t t;\n    pthread_create(&t, NULL, work, NULL);\n    pthread_join(t, NULL);\n    printf("%d\\n", x);\n}\n```': {
            'answer': '7',
            'explanation': "The worker and main thread share x, and join waits for the assignment before printf (12. Threads.pptx slides 21, 25).\n\nJustification:\nSlides: 12. Threads.pptx slides 21, 25\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “Don't forget threads share memory, processes don't.”",
            'source': '12. Threads.pptx slides 21, 25; planning-resources/topics/threads_topic.txt, transcript notes on shared variables and outcomes (priority star).'},
        '⭐ Threads: What does the parent print?\n```c\nint x = 0;\nint main(void) {\n    if (fork() == 0) { x = 7; _exit(0); }\n    wait(NULL);\n    printf("%d\\n", x);\n}\n```': {
            'answer': '0',
            'explanation': 'fork gives the child its own ordinary global x; its assignment does not change the parent copy (12. Threads.pptx slides 5–8).\n\nJustification:\nSlides: 12. Threads.pptx slides 5–8\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “Your child process is not going to add any the global variables of its parent process.”',
            'source': '12. Threads.pptx slides 5–8; planning-resources/topics/threads_topic.txt, transcript note on forked globals (priority star).'},
        '⭐ Threads: A worker reads its argument after the creation loop ends. What value does it read?\n```c\nint i;\nvoid *work(void *p) { printf("%d\\n", *(int *)p); return NULL; }\nint main(void) {\n    pthread_t t[3]; int j;\n    for (i = 0; i < 3; i++)\n        pthread_create(&t[i], NULL, work, &i);\n    for (j = 0; j < 3; j++) pthread_join(t[j], NULL);\n}\n```': {
            'answer': '3',
            'explanation': 'Each worker receives the same address, so a worker that reads after the loop sees i = 3. The question concerns one such worker (12.1 Thread Sync.pptx slides 46–48).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slides 46–48\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “they all just pass data back and forth in slightly different ways.”',
            'source': '12.1 Thread Sync.pptx slides 46–48; planning-resources/topics/threads_topic.txt, transcript note on loop-variable arguments (priority star).'},
        '⭐ Threads: Is this argument safe to use after `pthread_create` returns? Why or why not?\n```c\nvoid *work(void *p) { printf("%d\\n", *(int *)p); free(p); return NULL; }\nint main(void) {\n    pthread_t t;\n    int *p = malloc(sizeof *p);\n    *p = 4;\n    pthread_create(&t, NULL, work, p);\n    pthread_join(t, NULL);\n}\n```': {
            'answer': 'Yes. The allocated int remains valid until the worker reads and frees it.',
            'explanation': 'The worker receives a pointer to a separately allocated object. Returning from pthread_create does not end that object’s lifetime; the worker reads 4 before freeing it (12.1 Thread Sync.pptx slide 50).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slide 50\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “they all just pass data back and forth in slightly different ways.”',
            'source': '12.1 Thread Sync.pptx slide 50; planning-resources/topics/threads_topic.txt, transcript note on separately allocated arguments (priority star).'},
        '⭐ Threads: Which data is shared by both workers?\n```c\nint total = 0;\nvoid *work(void *p) {\n    int local = *(int *)p;\n    total += local;\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b; int n = 2;\n    pthread_create(&a, NULL, work, &n);\n    pthread_create(&b, NULL, work, &n);\n    pthread_join(a, NULL); pthread_join(b, NULL);\n}\n```': {
            'answer': 'total and n',
            'explanation': "The global total and main’s n are accessible to both workers; each invocation has its own local instance (12.1 Thread Sync.pptx slides 4–7).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slides 4–7\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “what values are shared, what values aren't shared”",
            'source': '12.1 Thread Sync.pptx slides 4–7; planning-resources/topics/threads_topic.txt, transcript note on shared and nonshared variables (priority star).'},
        '⭐ Threads: What final count or counts can occur after two workers each execute work once?\n```c\nvolatile int cnt = 0;\nvoid *work(void *p) { cnt++; return NULL; }\nint main(void) {\n    pthread_t a, b;\n    pthread_create(&a, NULL, work, NULL);\n    pthread_create(&b, NULL, work, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n    printf("%d\\n", cnt);\n}\n```': {
            'answer': '1 or 2',
            'explanation': 'The read-modify-write operations can overlap and lose one increment, or run in sequence. volatile supplies no mutual exclusion (12.1 Thread Sync.pptx slides 9–14).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slides 9–14\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “identify some race conditions”',
            'source': '12.1 Thread Sync.pptx slides 9–14; planning-resources/topics/threads_topic.txt, transcript note on interleavings (priority star).'},
        '⭐ Threads: A worker must update cnt without losing increments. Which code belongs around cnt++?\n```c\nvolatile long cnt = 0;\nsem_t mutex;\nvoid *work(void *p) {\n    /* insert synchronization around this update */\n    cnt++;\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b;\n    Sem_init(&mutex, 0, 1);\n    pthread_create(&a, NULL, work, NULL);\n    pthread_create(&b, NULL, work, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n    printf("%ld\\n", cnt);\n}\n```': {
            'answer': 'P(&mutex); cnt++; V(&mutex);',
            'explanation': 'The binary semaphore must be acquired before and released after the shared update (12.1 Thread Sync.pptx slide 20).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slide 20\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “I wrote code that really could use a semaphore, but I didn\'t put a semaphore in.”',
            'source': '12.1 Thread Sync.pptx slide 20; planning-resources/topics/threads_topic.txt, transcript note on omitted semaphore (priority star).'},
        '⭐ Threads: With mutex initially 1 and cnt initially 0, what does this code allow for two workers?\n```c\nint cnt = 0;\nsem_t mutex;\nvoid *work(void *p) {\n    P(&mutex);\n    cnt++;\n    V(&mutex);\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b;\n    Sem_init(&mutex, 0, 1);\n    pthread_create(&a, NULL, work, NULL);\n    pthread_create(&b, NULL, work, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n    printf("%d\\n", cnt);\n}\n```': {
            'answer': '2',
            'explanation': "The mutex serializes both increments; joining both workers ensures both updates finish (12.1 Thread Sync.pptx slide 20).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slide 20\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “what's thread safe, what's not thread safe”",
            'source': '12.1 Thread Sync.pptx slide 20; planning-resources/topics/threads_topic.txt, transcript note on synchronization outcomes (priority star).'},
        'Threads: If the buffer is empty, where can a consumer stop?\n```c\ntypedef struct {\n    int *buf, n, front, rear;\n    sem_t mutex, slots, items;\n} sbuf_t;\nint take(sbuf_t *s) {\n    P(&s->items);\n    P(&s->mutex);\n    int x = s->buf[(++s->front) % s->n];\n    V(&s->mutex);\n    V(&s->slots);\n    return x;\n}\nint main(void) {\n    int buf[2];\n    sbuf_t s = {.buf = buf, .n = 2, .front = 0, .rear = 0};\n    Sem_init(&s.mutex, 0, 1);\n    Sem_init(&s.slots, 0, 2);\n    Sem_init(&s.items, 0, 0);\n    return take(&s);\n}\n```': {
            'answer': 'P(&s->items)',
            'explanation': 'An empty buffer has items = 0, so the consumer waits at P(items) (12.1 Thread Sync.pptx slides 27, 29).',
            'source': '12.1 Thread Sync.pptx slides 27, 29.'},
        'Threads: If a buffer of capacity 2 is full, where can a producer stop?\n```c\ntypedef struct {\n    int *buf, n, front, rear;\n    sem_t mutex, slots, items;\n} sbuf_t;\nvoid put(sbuf_t *s, int x) {\n    P(&s->slots);\n    P(&s->mutex);\n    s->buf[(++s->rear) % s->n] = x;\n    V(&s->mutex);\n    V(&s->items);\n}\nint main(void) {\n    int buf[2] = {4, 7};\n    sbuf_t s = {.buf = buf, .n = 2, .front = 0, .rear = 0};\n    Sem_init(&s.mutex, 0, 1);\n    Sem_init(&s.slots, 0, 0);\n    Sem_init(&s.items, 0, 2);\n    put(&s, 9);\n}\n```': {
            'answer': 'P(&s->slots)',
            'explanation': 'A full buffer has slots = 0, so insertion waits for an available slot (12.1 Thread Sync.pptx slides 27–28).',
            'source': '12.1 Thread Sync.pptx slides 27–28.'},
        'Threads: Two workers run this code with id 0 and 1. Which state can deadlock?\n```c\nsem_t lock[2];\nint cnt = 0;\nvoid *work(void *p) {\n    long id = (long)p;\n    P(&lock[id]);\n    P(&lock[1 - id]);\n    cnt++;\n    V(&lock[1 - id]);\n    V(&lock[id]);\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b;\n    Sem_init(&lock[0], 0, 1);\n    Sem_init(&lock[1], 0, 1);\n    pthread_create(&a, NULL, work, (void *)0);\n    pthread_create(&b, NULL, work, (void *)1);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n}\n```': {
            'answer': 'Each worker holds its first lock',
            'explanation': 'Worker 0 can hold lock[0] while worker 1 holds lock[1]; each then waits for the other lock (12.1 Thread Sync.pptx slide 52).',
            'source': '12.1 Thread Sync.pptx slide 52.'},
        'Threads: Which acquisition order removes the circular wait in this code?\n```c\nsem_t lock[2];\nint cnt = 0;\nvoid *work(void *p) {\n    long id = (long)p;\n    P(&lock[id]);\n    P(&lock[1 - id]);\n    cnt++;\n    V(&lock[1 - id]);\n    V(&lock[id]);\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b;\n    Sem_init(&lock[0], 0, 1);\n    Sem_init(&lock[1], 0, 1);\n    pthread_create(&a, NULL, work, (void *)0);\n    pthread_create(&b, NULL, work, (void *)1);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n}\n```': {
            'answer': 'Both acquire lock[0], then lock[1]',
            'explanation': 'A common lock order prevents the opposite-order circular wait (12.1 Thread Sync.pptx slide 54).',
            'source': '12.1 Thread Sync.pptx slide 54.'},
        'Threads: Why is this function unsafe when two workers call it, and how could each worker keep separate state?\n```c\nstatic int next = 1;\nint next_value(void) {\n    next = next * 3 + 1;\n    return next;\n}\nvoid *work(void *p) {\n    int value = next_value();\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b;\n    pthread_create(&a, NULL, work, NULL);\n    pthread_create(&b, NULL, work, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n}\n```': {
            'answer': 'Both update shared static state; pass each worker a distinct state object to a function that updates that object.',
            'explanation': 'The static next can race across calls. Passing a separate state object per worker removes that shared update, as in the rand_r example (12.1 Thread Sync.pptx slides 40–41). The multiplier is shortened from the slide example.',
            'source': '12.1 Thread Sync.pptx slides 40–41.'},
        'Threads: How many times is init_count called when two workers execute serve?\n```c\nstatic int byte_cnt;\nstatic pthread_once_t once = PTHREAD_ONCE_INIT;\nvoid init_count(void) { byte_cnt = 0; }\nvoid serve(void) {\n    pthread_once(&once, init_count);\n    /* use byte_cnt */\n}\nvoid *work(void *p) { serve(); return NULL; }\nint main(void) {\n    pthread_t a, b;\n    pthread_create(&a, NULL, work, NULL);\n    pthread_create(&b, NULL, work, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n}\n```': {
            'answer': 'Once',
            'explanation': 'pthread_once calls the initializer once across workers (12.1 Thread Sync.pptx slides 36–37).',
            'source': '12.1 Thread Sync.pptx slides 36–37.'},
        'Threads: After the worker is detached, what does main need to do to reclaim its thread resources?\n```c\nvoid *worker(void *p) {\n    pthread_detach(pthread_self());\n    return NULL;\n}\nint main(void) {\n    pthread_t t;\n    pthread_create(&t, NULL, worker, NULL);\n    pthread_exit(NULL);\n}\n```': {
            'answer': 'Nothing; it is detached',
            'explanation': 'A detached thread releases its resources when it terminates (12. Threads.pptx slides 26, 28).',
            'source': '12. Threads.pptx slides 26, 28.'},
        'Threads: A writer holds w. Which reader action can block until that writer finishes?\n```c\nint readcnt = 0;\nsem_t mutex, w;\nvoid *reader(void *p) {\n    P(&mutex);\n    readcnt++;\n    if (readcnt == 1) P(&w);\n    V(&mutex);\n    /* read shared data */\n    P(&mutex);\n    readcnt--;\n    if (readcnt == 0) V(&w);\n    V(&mutex);\n    return NULL;\n}\nvoid *writer(void *p) {\n    P(&w);\n    /* write shared data */\n    V(&w);\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b;\n    Sem_init(&mutex, 0, 1);\n    Sem_init(&w, 0, 1);\n    pthread_create(&a, NULL, writer, NULL);\n    pthread_create(&b, NULL, reader, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n}\n```': {
            'answer': 'The first reader waits at P(&w)',
            'explanation': 'The first reader takes w to exclude writers; it waits there while a writer holds w (12.1 Thread Sync.pptx slide 32).',
            'source': '12.1 Thread Sync.pptx slide 32.'},
        '⭐ Threads: What does the worker print when main passes its loop index as a value?\n```c\nvoid *work(void *p) {\n    printf("%ld\\n", (long)p);\n    return NULL;\n}\nint main(void) {\n    pthread_t t[3]; long i;\n    for (i = 0; i < 3; i++)\n        pthread_create(&t[i], NULL, work, (void *)i);\n    for (i = 0; i < 3; i++) pthread_join(t[i], NULL);\n}\n```\nWhich set of values is printed, in any order?': {
            'answer': '0, 1, 2',
            'explanation': 'Each creation passes the current index value, so later loop changes cannot alter that worker’s argument (12.1 Thread Sync.pptx slide 4).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slide 4\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “they all just pass data back and forth in slightly different ways.”',
            'source': '12.1 Thread Sync.pptx slide 4; planning-resources/topics/threads_topic.txt, transcript note on alternate argument passing (priority star).'},
        'Threads: What keeps the worker able to print after main reaches its last statement?\n```c\nvoid *work(void *p) { puts("worker"); return NULL; }\nint main(void) {\n    pthread_t t;\n    pthread_create(&t, NULL, work, NULL);\n    pthread_exit(NULL);\n}\n```': {
            'answer': 'pthread_exit ends main’s thread while the worker continues',
            'explanation': 'The slide’s sharing example ends the initial thread with Pthread_exit so created threads can finish (12.1 Thread Sync.pptx slide 4).',
            'source': '12.1 Thread Sync.pptx slide 4.'},
        '⭐ Threads: What can go wrong with the argument passed to the first worker?\n```c\nint listenfd;\nvoid *worker(void *p) {\n    int fd = *(int *)p;\n    echo(fd);\n    return NULL;\n}\nint main(void) {\n    int connfd;\n    pthread_t t;\n    listenfd = Open_listenfd("8080");\n    for (;;) {\n        connfd = Accept(listenfd, NULL, NULL);\n        pthread_create(&t, NULL, worker, &connfd);\n    }\n}\n```': {
            'answer': 'It can read a later connection descriptor',
            'explanation': "Main reuses the same connfd object; a worker may dereference its address after main overwrites it (12. Threads.pptx slides 27–30).\n\nJustification:\nSlides: 12. Threads.pptx slides 27–30\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “which of them is safe and which of them isn't safe”",
            'source': '12. Threads.pptx slides 27–30; planning-resources/topics/threads_topic.txt, transcript notes on argument passing and socket ownership (priority star).'},
        '⭐ Threads: Which variable has one instance shared by both worker calls?\n```c\nvoid *work(void *p) {\n    static int calls = 0;\n    int local = 0;\n    calls++;\n    local++;\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b;\n    pthread_create(&a, NULL, work, NULL);\n    pthread_create(&b, NULL, work, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n}\n```': {
            'answer': 'calls',
            'explanation': "The static local has one shared instance, while each invocation has its own automatic local (12.1 Thread Sync.pptx slides 4–7).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slides 4–7\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “what values are shared, what values aren't shared”",
            'source': '12.1 Thread Sync.pptx slides 4–7; planning-resources/topics/threads_topic.txt, transcript note on static shared state (priority star).'},
        'Threads: Why must the copy occur while mutex is held?\n```c\nsem_t mutex;\nchar *safe_time(const time_t *t, char *out) {\n    P(&mutex);\n    char *p = ctime(t);\n    strcpy(out, p);\n    V(&mutex);\n    return out;\n}\nvoid *work(void *p) {\n    time_t now = 0;\n    char out[32];\n    safe_time(&now, out);\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b;\n    Sem_init(&mutex, 0, 1);\n    pthread_create(&a, NULL, work, NULL);\n    pthread_create(&b, NULL, work, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n}\n```': {
            'answer': 'ctime uses shared result storage',
            'explanation': 'The lock keeps another call from replacing ctime’s shared result before it is copied into caller storage (12.1 Thread Sync.pptx slide 42).',
            'source': '12.1 Thread Sync.pptx slide 42.'},
        'Threads: After one insertion into this initially empty buffer of capacity 2, what are slots and items?\n```c\ntypedef struct {\n    int *buf, n, front, rear;\n    sem_t mutex, slots, items;\n} sbuf_t;\nint main(void) {\n    int buf[2];\n    sbuf_t s = {.buf = buf, .n = 2, .front = 0, .rear = 0};\n    Sem_init(&s.mutex, 0, 1);\n    Sem_init(&s.slots, 0, 2);\n    Sem_init(&s.items, 0, 0);\n    P(&s.slots);\n    P(&s.mutex);\n    s.buf[(++s.rear) % s.n] = 9;\n    V(&s.mutex);\n    V(&s.items);\n}\n```': {
            'answer': 'slots = 1, items = 1',
            'explanation': 'Insertion consumes one available slot and announces one available item (12.1 Thread Sync.pptx slides 27–28).',
            'source': '12.1 Thread Sync.pptx slides 27–28.'},
        'Threads: Two readers are active, so readcnt is 2, and a writer is waiting on w. After each reader runs this exit code, when can the writer proceed, and why?\n```c\nint readcnt = 2;\nsem_t mutex, w;\nvoid *reader_exit(void *p) {\n    P(&mutex);\n    readcnt--;\n    if (readcnt == 0) V(&w);\n    V(&mutex);\n    return NULL;\n}\nvoid *writer(void *p) {\n    P(&w);\n    /* write shared data */\n    V(&w);\n    return NULL;\n}\nint main(void) {\n    pthread_t a, b, c;\n    Sem_init(&mutex, 0, 1);\n    Sem_init(&w, 0, 0); /* two readers already hold w */\n    pthread_create(&a, NULL, writer, NULL);\n    pthread_create(&b, NULL, reader_exit, NULL);\n    pthread_create(&c, NULL, reader_exit, NULL);\n    pthread_join(a, NULL);\n    pthread_join(b, NULL);\n    pthread_join(c, NULL);\n}\n```': {
            'answer': 'After the second reader exits',
            'explanation': 'The first reader leaves readcnt at 1 and does not release w. The second brings readcnt to 0 and calls V(&w), allowing the waiting writer to proceed (12.1 Thread Sync.pptx slide 32).',
            'source': '12.1 Thread Sync.pptx slide 32.'},
        "⭐ Threads: Give one possible printout. Each putchar call prints one character.\n```c\nvoid *a(void *p) {\n    putchar('A');\n    putchar('B');\n    return NULL;\n}\nvoid *b(void *p) {\n    putchar('1');\n    putchar('2');\n    return NULL;\n}\nint main(void) {\n    pthread_t x, y;\n    pthread_create(&x, NULL, a, NULL);\n    pthread_create(&y, NULL, b, NULL);\n    pthread_join(x, NULL);\n    pthread_join(y, NULL);\n}\n```": {
            'answer': 'A1B2',
            'explanation': 'A precedes B within one worker and 1 precedes 2 within the other. A1B2 preserves both orders (12.1 Thread Sync.pptx slides 9–14).\n\nJustification:\nSlides: 12.1 Thread Sync.pptx slides 9–14\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “ask you about print statements.”',
            'source': '12.1 Thread Sync.pptx slides 9–14; planning-resources/topics/threads_topic.txt, transcript note on possible output under interleavings (priority star).'},
    },
    "Networking": {
        '⭐ Networking: A host obtains an IP address automatically when joining a network. Which protocol supplies it?': {
            'answer': 'DHCP',
            'explanation': 'DHCP assigns an IP address automatically.\n\nJustification:\nSlides: 11. Networking.pptx slide 15\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “IPv4, IPv6, TCP, UDP, MAC, DHCP”',
            'source': '11. Networking.pptx slide 15; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '⭐ Networking: Which identifier does the data-link layer use for the source and destination of a local frame?': {
            'answer': 'MAC address',
            'explanation': 'MAC addresses identify a frame’s source and destination on slide 7.\n\nJustification:\nSlides: 11. Networking.pptx slide 7\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “IPv4, IPv6, TCP, UDP, MAC, DHCP”',
            'source': '11. Networking.pptx slide 7; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '⭐ Networking: A gateway substitutes its public address for the private source address of an outgoing packet. Which mechanism is this?': {
            'answer': 'NAT',
            'explanation': 'Source NAT changes the address used to send a local request to a public server (11. Networking.pptx slides 26–28).\n\nJustification:\nSlides: 11. Networking.pptx slides 26–28\nStar: transcripts/dec3_final.txt: “what is NAT, proxies, encapsulation, TCP, UDP, HTTP, high level”',
            'source': '11. Networking.pptx slides 26–28; transcripts/dec3_final.txt, closing networking discussion (priority star).'},
        '⭐ Networking: A service acts as a server to a client and as a client to an origin server. What is it?': {
            'answer': 'Proxy',
            'explanation': 'A proxy is the intermediary described on slide 30.\n\nJustification:\nSlides: 11. Networking.pptx slide 30\nStar: transcripts/dec3_final.txt: “what is NAT, proxies, encapsulation, TCP, UDP, HTTP, high level”',
            'source': '11. Networking.pptx slide 30; transcripts/dec3_final.txt, closing networking discussion (priority star).'},
        '⭐ Networking: Each network layer adds its own header and treats the upper-layer packet as payload. What is this called?': {
            'answer': 'Encapsulation',
            'explanation': 'Slide 12 defines this layering of headers as encapsulation.\n\nJustification:\nSlides: 11. Networking.pptx slide 12\nStar: transcripts/dec3_final.txt: “what is NAT, proxies, encapsulation, TCP, UDP, HTTP, high level”',
            'source': '11. Networking.pptx slide 12; transcripts/dec3_final.txt, closing networking discussion (priority star).'},
        '⭐ Networking: A receiving application reads bytes in the sender’s original order despite a lost network segment. Which transport provides this, and how does it achieve that result?': {
            'answer': 'TCP. It uses sequence numbers for in-order delivery and acknowledgments to detect missing data and retransmit it.',
            'explanation': 'TCP provides in-order transfer with sequence numbers and acknowledgments; missing data can be retransmitted (11. Networking.pptx slides 36, 38).',
            'source': '11. Networking.pptx slides 36, 38; transcripts/dec3_final.txt, TCP/UDP difference discussion (priority star).'},
        '⭐ Networking: A service sends a sequence of self-contained readings. If one reading is lost, later readings are still useful. Which transport should it use, and what is the tradeoff?': {
            'answer': 'UDP. Later readings can be used without recovering the lost one, but delivery and ordering are not guaranteed.',
            'explanation': 'UDP is the simpler transport when timely delivery matters more than TCP’s reliable, ordered transfer (11. Networking.pptx slides 36, 49).\n\nJustification:\nSlides: 11. Networking.pptx slides 36, 49\nStar: transcripts/dec3_final.txt: “understanding why you might pick one of the protocols over the other.”',
            'source': '11. Networking.pptx slides 36, 49; transcripts/dec3_final.txt, TCP/UDP selection discussion (priority star).'},
        '⭐ Networking: What are the three steps of the TCP handshake?': {
            'answer': 'The client sends SYN, the server replies SYN-ACK, and the client sends ACK.',
            'explanation': 'The TCP connection begins with a three-way exchange of SYN, SYN-ACK, and ACK (11. Networking.pptx slides 39, 59).',
            'source': '11. Networking.pptx slides 39, 59; planning-resources/topics/networking_topic.txt, transcript note on the basic TCP handshake (priority star).'},
        'Networking: A TCP sender has a payload size of 250 bytes and more data queued. It sends 750 bytes with no acknowledgment before stopping. What made it stop, and what will it do if it continues to get no acknowledgment?': {
            'answer': 'Its 750-byte sending window is full. If no acknowledgment arrives before the retransmission timeout, it resends unacknowledged data.',
            'explanation': 'Three 250-byte payloads fill a 750-byte window. The window limits unacknowledged data; if acknowledgment does not arrive, TCP retransmits outstanding data (11. Networking.pptx slides 38, 41).',
            'source': '11. Networking.pptx slides 38, 40–41.'},
        '⭐ Networking: A TCP sender starts with a congestion window of 8 units. Rounds 1, 2, and 4 have no loss; round 3 has a packet loss. Which window history is consistent with AIMD? Each sequence shows the starting window followed by its size after each round.': {
            'choices': {'A': '8 → 9 → 10 → 9 → 10', 'B': '8 → 16 → 32 → 16 → 32', 'C': '8 → 9 → 10 → 5 → 6', 'D': '8 → 9 → 10 → 5 → 10', 'E': '8 → 7 → 6 → 3 → 2'},
            'correct_answer': 'C',
            'explanation': 'The successful rounds increase the window by one unit each. Loss halves it from 10 to 5, and the next successful round raises it to 6 (11. Networking.pptx slide 44).\n\nJustification:\nSlides: 11. Networking.pptx slides 44–46\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “the additive increase, multiplicative decrease.”',
            'source': '11. Networking.pptx slides 44–46; transcripts/dec3_final.txt, flow-control example (priority star).'},
        '⭐ Networking: A computer transfers a 1,536-byte file using TCP/IP. The maximum payload size is 256 bytes. TCP and IPv4 headers are 20 bytes each. How many bytes are sent?': {
            'answer': '1,776 bytes.',
            'explanation': 'The file requires 1,536 / 256 = 6 packets. Each has 40 bytes of TCP/IP headers, so 1,536 + 6 × 40 = 1,776 bytes (11. Networking.pptx slide 47).',
            'source': '11. Networking.pptx slides 47–48; transcripts/dec3_final.txt, protocol-overhead example (priority star).'},
        '⭐ Networking: A TCP sender has a congestion window of 200 bytes. If the receiver wants the sender to pause sending new data, what should it do?': {
            'answer': 'Advertise a zero-byte receive window.',
            'explanation': 'The receiver uses the TCP window field to tell the sender to stop sending new data while it cannot accept more (11. Networking.pptx slide 42).',
            'source': '11. Networking.pptx slide 42; transcripts/dec3_final.txt, flow-control example (priority star).'},
        '⭐ Networking: Explain what bind(), listen(), and accept() do in a TCP server. What does accept() return?': {
            'answer': 'bind() associates a local address with a descriptor; listen() prepares it for incoming requests; accept() waits for a request and returns a separate connected descriptor.',
            'explanation': 'The server assigns its local address with bind, changes the descriptor to a listening one with listen, and receives a connected descriptor from accept (11. Networking.pptx slides 60–62, 65).',
            'source': '11. Networking.pptx slides 60–62, 65; planning-resources/topics/networking_topic.txt, transcript note on socket setup functions (priority star).'},
        '⭐ Networking: A client has an endpoint descriptor and a server address. Which call initiates communication with that server?': {
            'answer': 'connect()',
            'explanation': 'The client calls connect with the server address; on success its descriptor is ready for I/O (11. Networking.pptx slide 63).',
            'source': '11. Networking.pptx slide 63; planning-resources/topics/networking_topic.txt, transcript note on socket setup functions (priority star).'},
        '⭐ Networking: What high-level role does HTTP play?': {
            'answer': 'Application protocol for web traffic',
            'explanation': 'The course identifies HTTP as a web application service on TCP port 80 (slide 36); the transcript limits it to high-level recognition.\n\nJustification:\nSlides: 11. Networking.pptx slide 36\nStar: transcripts/dec3_final.txt: “what is NAT, proxies, encapsulation, TCP, UDP, HTTP, high level”',
            'source': '11. Networking.pptx slide 36; transcripts/dec3_final.txt, HTTP recognition discussion (priority star).'},
        '⭐ Networking: Which protocol uses destination IP addresses to get packets from one computer to another?': {
            'answer': 'IP',
            'explanation': 'IP carries packets between computers using IP addresses (11. Networking.pptx slide 15).\n\nJustification:\nSlides: 11. Networking.pptx slide 15\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “IPv4, IPv6, TCP, UDP, MAC, DHCP”',
            'source': '11. Networking.pptx slide 15; planning-resources/topics/networking_topic.txt, transcript note naming IPv4 and IPv6 (priority star).'},
        'Networking: A host has an IP address and needs the corresponding local hardware address. Which protocol maps it?': {
            'answer': 'ARP',
            'explanation': 'ARP maps IP addresses to MAC addresses (11. Networking.pptx slide 7).',
            'source': '11. Networking.pptx slide 7.'},
        '⭐ Networking: A program needs an endpoint descriptor from the kernel before using the network. Which call obtains it?': {
            'answer': 'socket()',
            'explanation': 'Clients and servers use socket to create a socket descriptor (11. Networking.pptx slide 58).',
            'source': '11. Networking.pptx slide 58; planning-resources/topics/networking_topic.txt, transcript note on socket setup functions (priority star).'},
        '⭐ Networking: After a server obtains a second descriptor for one peer, which descriptor does it use for the next peer’s request?': {
            'answer': 'The original listening descriptor.',
            'explanation': 'The original descriptor remains for incoming requests; the new connected descriptor serves that peer (11. Networking.pptx slide 65).',
            'source': '11. Networking.pptx slide 65; planning-resources/topics/networking_topic.txt, transcript note on listening and connected descriptors (priority star).'},
        '⭐ Networking: What is AIMD?': {
            'answer': 'Additive increase, multiplicative decrease: increase the congestion window by a fixed amount after a loss-free round, and reduce it by a fraction after loss.',
            'explanation': 'Slide 44 names AIMD and describes its fixed increase and fractional decrease.\n\nJustification:\nSlides: 11. Networking.pptx slide 44\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “the additive increase, multiplicative decrease.”',
            'source': '11. Networking.pptx slide 44; planning-resources/topics/networking_topic.txt, transcript note on AIMD (priority star).'},
        '⭐ Networking: A TCP sender loses a packet. What does it do next to prevent flooding the receiver?': {
            'answer': 'It halves its congestion window.',
            'explanation': 'In the lecture’s AIMD example, loss causes multiplicative decrease, such as halving the congestion window (11. Networking.pptx slide 44).\n\nJustification:\nSlides: 11. Networking.pptx slide 44\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “the additive increase, multiplicative decrease.”',
            'source': '11. Networking.pptx slide 44; planning-resources/topics/networking_topic.txt, transcript note on AIMD (priority star).'},
        'Networking: Two organizations both assign 192.168.1.10 to a laptop. Why can both use that address?': {
            'answer': 'It is a private address used within each local network, so it need not be unique across the public Internet.',
            'explanation': 'Private addresses are not publicly reachable and can be reused by separate organizations (11. Networking.pptx slide 25).',
            'source': '11. Networking.pptx slide 25.'},
        'Networking: How many bits are in an IPv4 address, and how many distinct addresses can those bits represent?': {
            'answer': '32 bits and 2^32, or 4,294,967,296, distinct addresses.',
            'explanation': 'Each of the four IPv4 address fields contains eight bits, giving 32 bits total. Those bits have 2^32 possible combinations (11. Networking.pptx slide 14).',
            'source': '11. Networking.pptx slide 14; transcripts/files - networking 27 mins (transcribed on 09-Dec-2026 21-51-11).txt, IPv4 address limit.'},
        'Networking: Which of 203.0.113.17, 203.0.113.300, and 203:0:113:17 is a valid IPv4 dotted-decimal address? Explain why.': {
            'answer': '203.0.113.17. It has four decimal fields separated by dots, and each field is between 0 and 255.',
            'explanation': 'An IPv4 dotted-decimal address has four one-byte decimal fields. 300 exceeds one byte, and colons are not dotted-decimal separators (11. Networking.pptx slide 14).',
            'source': '11. Networking.pptx slide 14; transcripts/files - networking 27 mins (transcribed on 09-Dec-2026 21-51-11).txt, IPv4 dotted-decimal explanation.'},
        'Networking: One router handles both IPv4 and IPv6 traffic. Another carries an IPv6 packet across an IPv4-only network. Name and explain the two approaches.': {
            'answer': 'The first router uses dual stack: it supports both IPv4 and IPv6. The second uses tunneling: it wraps the IPv6 packet in an IPv4 packet for passage across the IPv4 network, then removes the outer packet at the far end.',
            'explanation': 'Dual stack lets a router communicate using either IP version. Tunneling carries traffic for one version through a network using the other (11. Networking.pptx slide 33).',
            'source': '11. Networking.pptx slide 33; transcripts/files - networking 27 mins (transcribed on 09-Dec-2026 21-51-11).txt, IPv4/IPv6 tunneling explanation.'},
        '⭐ Networking: What does DHCP do?': {
            'answer': 'It automatically assigns a host an IP address.',
            'explanation': 'DHCP supplies an IP address automatically (11. Networking.pptx slide 15).',
            'source': '11. Networking.pptx slide 15; planning-resources/topics/networking_topic.txt, transcript note naming DHCP (priority star).'},
        '⭐ Networking: What is a MAC address used for?': {
            'answer': 'It identifies the source or destination of data on a local link.',
            'explanation': 'Slide 7 identifies MAC addresses as data-link source and destination identifiers.',
            'source': '11. Networking.pptx slide 7; planning-resources/topics/networking_topic.txt, transcript note naming MAC (priority star).'},
        '⭐ Networking: What does NAT do?': {
            'answer': 'It translates packet addresses between a private network and a public network.',
            'explanation': 'The lecture shows a gateway replacing a local source address for an outgoing request and routing the response back (11. Networking.pptx slides 26–28).',
            'source': '11. Networking.pptx slides 26–28; transcripts/dec3_final.txt, NAT recognition discussion (priority star).'},
        '⭐ Networking: What does a proxy do?': {
            'answer': 'It acts as an intermediary between a client and an origin server.',
            'explanation': 'The proxy acts like a server to the client and a client to the origin server (11. Networking.pptx slide 30).',
            'source': '11. Networking.pptx slide 30; transcripts/dec3_final.txt, proxy recognition discussion (priority star).'},
        '⭐ Networking: What is encapsulation?': {
            'answer': 'Each network layer adds its header around the data from the layer above.',
            'explanation': 'A layer treats the upper layer, including its headers, as payload and adds its own header (11. Networking.pptx slide 12).',
            'source': '11. Networking.pptx slide 12; transcripts/dec3_final.txt, encapsulation recognition discussion (priority star).'},
        '⭐ Networking: What does TCP provide?': {
            'answer': 'Reliable, in-order delivery of data between programs.',
            'explanation': 'TCP uses sequence numbers and acknowledgments for reliable ordered transfer (11. Networking.pptx slide 36).',
            'source': '11. Networking.pptx slide 36; transcripts/dec3_final.txt, TCP/UDP difference discussion (priority star).'},
        '⭐ Networking: What does UDP provide?': {
            'answer': 'A simpler transport that can deliver data without TCP’s reliability and ordering guarantees.',
            'explanation': 'Slide 49 presents UDP for cases where speed matters more than TCP’s assurances.',
            'source': '11. Networking.pptx slides 36, 49; transcripts/dec3_final.txt, TCP/UDP difference discussion (priority star).'},
        '⭐ Networking: What does IP do?': {
            'answer': 'It carries data from one computer to another using IP addresses.',
            'explanation': 'Slide 15 describes IP as the protocol for moving data between computers.',
            'source': '11. Networking.pptx slide 15; planning-resources/topics/networking_topic.txt, transcript note naming IPv4 and IPv6 (priority star).'},
        'Networking: What does ARP do?': {
            'answer': 'It maps between IP and MAC addresses on a local network.',
            'explanation': 'Slide 7 describes ARP as mapping MAC and IP addresses.',
            'source': '11. Networking.pptx slide 7.'},
        '⭐ Networking: What does socket() do?': {
            'answer': 'It creates a socket descriptor for a client or server.',
            'explanation': 'Both clients and servers call socket to obtain a descriptor (11. Networking.pptx slide 58).',
            'source': '11. Networking.pptx slide 58; planning-resources/topics/networking_topic.txt, transcript note on socket functions (priority star).'},
        '⭐ Networking: What does connect() do?': {
            'answer': 'It attempts to establish a client connection to a server address.',
            'explanation': 'On success, the client descriptor is ready for reading and writing (11. Networking.pptx slide 63).',
            'source': '11. Networking.pptx slide 63; planning-resources/topics/networking_topic.txt, transcript note on socket functions (priority star).'},
        '⭐ Networking: What is a listening descriptor used for?': {
            'answer': 'It receives incoming client requests so the server can accept new clients.',
            'explanation': 'The listening descriptor remains the endpoint for client requests, while each accepted client gets a separate descriptor (11. Networking.pptx slide 65).',
            'source': '11. Networking.pptx slide 65; planning-resources/topics/networking_topic.txt, transcript note on listening and connected sockets (priority star).'},
        'Networking: What is a private IP address?': {
            'answer': 'An address usable within a local network that is not directly reachable over the public Internet.',
            'explanation': 'Slide 25 describes private addresses as local and reusable across organizations.',
            'source': '11. Networking.pptx slide 25.'},
        'Networking: What is dual stack?': {
            'answer': 'A router or host supporting both IPv4 and IPv6 communication.',
            'explanation': 'Slide 33 describes dual-stack routers as supporting both protocols during the transition.',
            'source': '11. Networking.pptx slide 33.'},
        'Networking: What is tunneling?': {
            'answer': 'Wrapping one protocol’s packet inside another protocol’s packet so it can cross a network using the outer protocol.',
            'explanation': 'The lecture shows IPv6 traffic carried across an IPv4 network by encapsulating it (11. Networking.pptx slides 28, 33).',
            'source': '11. Networking.pptx slides 28, 33.'},
    },
    "Parity and error correction": {
        '⭐ Parity and error correction: Does 11010101 pass an even-parity check?': {
            'answer': 'No, it has five 1 bits',
            'explanation': '11010101 contains five 1 bits, an odd count (slide 8).\n\nJustification:\nSlides: 11. Networking.pptx slide 8\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “If I give you eight bits, maybe you have a two digit hex number and say, I want this to pass an even parity check.”',
            'source': '11. Networking.pptx slide 8; transcripts/dec3_final.txt, eight-bit even-parity example (priority star).'},
        '⭐ Parity and error correction: What parity bit makes 0110100X have even parity?': {
            'answer': '1',
            'explanation': 'The seven data bits contain three 1s, so X = 1 makes the count four (slide 8).\n\nJustification:\nSlides: 11. Networking.pptx slide 8\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “If I give you a seven bit number and tell you I want it to pass an even parity check, can you give me the eight bit value?”',
            'source': '11. Networking.pptx slide 8; transcripts/dec3_final.txt, missing parity-bit discussion (priority star).'},
        '⭐ Parity and error correction: A sender has the seven-bit data value `0x35`. What bit must it append to make an odd-parity byte?': {
            'answer': '1',
            'explanation': 'The seven-bit value 0x35 is 0110101, which contains four 1 bits. Appending 1 makes the total odd.\n\nJustification:\nSlides: 11. Networking.pptx slide 8\nStar: transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt: “maybe you have a two digit hex number”\nStar: transcripts/dec3_final.txt: “What should the 8-bit be to pass an odd parity check?”',
            'source': '11. Networking.pptx slide 8; transcripts/final exam breakdown and unrelated lecture (transcribed on 09-Dec-2026 22-59-50).txt, hexadecimal parity example; transcripts/dec3_final.txt, odd-parity example (priority star).'},
        '⭐ Parity and error correction: Which statement about one-dimensional even parity and flipped bits is true?': {
            'choices': {'A': 'It detects any odd number of flipped bits', 'B': 'It detects an even number of flipped bits', 'C': 'It locates a single flipped bit', 'D': 'It corrects a single flipped bit'},
            'correct_answer': 'A',
            'explanation': 'An odd number of flips changes the parity; two flips preserve it. A single parity bit cannot locate the error (11. Networking.pptx slide 8).\n\nJustification:\nSlides: 11. Networking.pptx slide 8\nStar: transcripts/dec3_final.txt: “one-dimensional parity checking”',
            'source': '11. Networking.pptx slide 8; transcripts/dec3_final.txt, qualitative comparison discussion (priority star).'},
        '⭐ Parity and error correction: With even parity on every row and column, one data bit flips. What identifies its position?': {
            'answer': 'The failing row and column intersection',
            'explanation': 'The row and column checks locate a single flipped data bit at their intersection (slide 9).\n\nJustification:\nSlides: 11. Networking.pptx slide 9\nStar: transcripts/dec3_final.txt: “two-dimensional parity checking”',
            'source': '11. Networking.pptx slide 9; transcripts/dec3_final.txt, two-dimensional parity comparison (priority star).'},
        '⭐ Parity and error correction: Which statement about checksums and CRCs is true?': {
            'options': ['They detect corruption using extra check data', 'They correct a damaged bit using extra check data', 'They use no extra check data to detect corruption', 'They replace the payload with extra check data', 'They locate a damaged bit using the packet length'], 'answer': 'They detect corruption using extra check data',
            'explanation': "Slide 10 describes checksums and CRCs as added checks for data corruption; their check data adds overhead.\n\nJustification:\nSlides: 11. Networking.pptx slide 10\nStar: transcripts/dec3_final.txt: “CRC's checksums, two-dimensional parity checking and one-dimensional parity checking”",
            'source': '11. Networking.pptx slide 10; transcripts/dec3_final.txt, qualitative checksums/CRC discussion (priority star).'},
        '⭐ Parity and error correction: Which statement about a one-bit parity check is true?': {
            'choices': {'A': 'It adds one check bit to the protected data', 'B': 'It adds one check bit per data bit', 'C': 'It adds one check bit per byte of data', 'D': 'It adds a check row and a check column'},
            'correct_answer': 'A',
            'explanation': 'One-dimensional parity adds a single bit to force an even or odd count (11. Networking.pptx slide 8).\n\nJustification:\nSlides: 11. Networking.pptx slide 8\nStar: transcripts/dec3_final.txt: “What is the overhead to my communication protocol by using those protocols?”',
            'source': '11. Networking.pptx slide 8; transcripts/dec3_final.txt, qualitative overhead discussion (priority star).'},
        '⭐ Parity and error correction: Which method is described as offering stronger error detection than a simple checksum?': {
            'answer': 'CRC',
            'explanation': 'Slide 10 contrasts CRC’s more sophisticated check with a simple sum and says it has better error-detection properties.\n\nJustification:\nSlides: 11. Networking.pptx slide 10\nStar: transcripts/dec3_final.txt: “CRCs do a better job of error-checking.”',
            'source': '11. Networking.pptx slide 10; transcripts/dec3_final.txt, qualitative CRC/checksum discussion (priority star).'},
    },
}
