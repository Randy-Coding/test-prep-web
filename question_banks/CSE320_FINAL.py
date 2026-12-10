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
    "Networking": {
        '*Networking: A host obtains an IP address automatically when joining a network. Which protocol supplies it?': {
            'options': ['DHCP', 'TCP', 'ARP', 'HTTP', 'UDP'], 'answer': 'DHCP',
            'explanation': 'DHCP assigns an IP address automatically (11. Networking.pptx slide 15).',
            'source': '11. Networking.pptx slide 15; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '*Networking: Which identifier does the data-link layer use for the source and destination of a local frame?': {
            'options': ['Port number', 'MAC address', 'IP address', 'Sequence number', 'Subnet mask'], 'answer': 'MAC address',
            'explanation': 'MAC addresses identify a frame’s source and destination on slide 7.',
            'source': '11. Networking.pptx slide 7; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '*Networking: A gateway substitutes its public address for the private source address of an outgoing packet. Which mechanism is this?': {
            'options': ['Encapsulation', 'DHCP', 'NAT', 'ARP', 'Flow control'], 'answer': 'NAT',
            'explanation': 'Source NAT changes the address used to send a local request to a public server (11. Networking.pptx slides 26–28).',
            'source': '11. Networking.pptx slides 26–28; transcripts/dec3_final.txt, closing networking discussion (priority star).'},
        '*Networking: A service acts as a server to a client and as a client to an origin server. What is it?': {
            'options': ['Gateway', 'Proxy', 'Port', 'Subnet', 'Socket'], 'answer': 'Proxy',
            'explanation': 'A proxy is the intermediary described on slide 30.',
            'source': '11. Networking.pptx slide 30; transcripts/dec3_final.txt, closing networking discussion (priority star).'},
        '*Networking: Each network layer adds its own header and treats the upper-layer packet as payload. What is this called?': {
            'options': ['Forwarding', 'Encapsulation', 'Acknowledgment', 'Translation', 'Retransmission'], 'answer': 'Encapsulation',
            'explanation': 'Slide 12 defines this layering of headers as encapsulation.',
            'source': '11. Networking.pptx slide 12; transcripts/dec3_final.txt, closing networking discussion (priority star).'},
        '*Networking: Which transport protocol supplies reliable, in-order delivery using sequence numbers and acknowledgments?': {
            'options': ['UDP', 'IP', 'TCP', 'DHCP', 'HTTP'], 'answer': 'TCP',
            'explanation': 'TCP provides reliable ordered delivery with sequence numbers and ACKs (slide 36).',
            'source': '11. Networking.pptx slide 36; transcripts/dec3_final.txt, TCP/UDP discussion (priority star).'},
        '*Networking: An application favors timely live audio over retransmitting every lost packet. Which transport protocol fits that choice?': {
            'options': ['TCP', 'UDP', 'HTTP', 'ARP', 'DHCP'], 'answer': 'UDP',
            'explanation': 'Slide 49 offers UDP for speed-sensitive uses such as VoIP and live streams.',
            'source': '11. Networking.pptx slide 49; transcripts/dec3_final.txt, TCP/UDP selection discussion (priority star).'},
        '*Networking: What does the TCP three-way handshake establish?': {
            'options': ['A new IP address', 'A TCP communication session', 'A MAC address', 'A DNS hierarchy', 'A subnet mask'], 'answer': 'A TCP communication session',
            'explanation': 'TCP initiates a communication session with the handshake (slide 39).',
            'source': '11. Networking.pptx slides 39, 59; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '*Networking: A TCP segment receives no acknowledgment. What does TCP do to provide reliable delivery?': {
            'options': ['Change the IP address', 'Retransmit the segment', 'Switch to UDP', 'Discard the connection', 'Remove its header'], 'answer': 'Retransmit the segment',
            'explanation': 'The sender retransmits an unacknowledged segment (slide 38).',
            'source': '11. Networking.pptx slide 38; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '*Networking: A TCP congestion window starts at 8 units. One loss-free round adds 1 unit, then a loss halves it. What is the resulting window?': {
            'options': ['4 units', '4.5 units', '8 units', '9 units', '18 units'], 'answer': '4.5 units',
            'explanation': 'Additive increase yields 9; multiplicative decrease halves 9 to 4.5 (slide 44).',
            'source': '11. Networking.pptx slides 44–46; transcripts/dec3_final.txt, flow-control example (priority star).'},
        '*Networking: A packet contains 1,024 payload bytes and eight 40-byte headers. How many bytes are transmitted?': {
            'options': ['1,064', '1,280', '1,344', '1,600', '8,192'], 'answer': '1,344',
            'explanation': 'Header overhead is 8 × 40 = 320 bytes, giving 1,344 total (slides 47–48).',
            'source': '11. Networking.pptx slides 47–48; transcripts/dec3_final.txt, protocol-overhead example (priority star).'},
        '*Networking: The receiver advertises a window of zero. What should the sender do?': {
            'options': ['Send the next full window', 'Pause data transmission', 'Switch to UDP', 'Increase the window', 'Close its listening socket'], 'answer': 'Pause data transmission',
            'explanation': 'The advertised window communicates the receiver’s request to stop sending (slide 42).',
            'source': '11. Networking.pptx slide 42; transcripts/dec3_final.txt, flow-control discussion (priority star).'},
        '*Networking: A server needs to associate its socket with a local address. Which call does that?': {
            'options': ['accept', 'listen', 'bind', 'connect', 'socket'], 'answer': 'bind',
            'explanation': 'bind associates the server socket address with its descriptor (slide 60).',
            'source': '11. Networking.pptx slide 60; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '*Networking: Which call converts a server socket into a socket for incoming connection requests?': {
            'options': ['socket', 'bind', 'listen', 'accept', 'connect'], 'answer': 'listen',
            'explanation': 'listen converts an active descriptor to a listening descriptor (slide 61).',
            'source': '11. Networking.pptx slide 61; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '*Networking: A server wants a new connected descriptor for a waiting client. Which call returns it?': {
            'options': ['bind', 'socket', 'listen', 'accept', 'connect'], 'answer': 'accept',
            'explanation': 'accept waits for a request and returns a connected descriptor (slide 62).',
            'source': '11. Networking.pptx slides 62, 65; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        '*Networking: Which call does a client use to establish a connection to a server address?': {
            'options': ['listen', 'accept', 'connect', 'bind', 'close'], 'answer': 'connect',
            'explanation': 'connect attempts a client connection to the supplied server address (slide 63).',
            'source': '11. Networking.pptx slide 63; planning-resources/topics/networking_topic.txt, transcript notes (priority star).'},
        'Networking: Which IP version has 128-bit addresses?': {
            'options': ['IPv4', 'IPv6', 'TCP', 'UDP', 'ARP'], 'answer': 'IPv6',
            'explanation': 'The IPv4/IPv6 comparison gives IPv6 128-bit addresses (slide 34).',
            'source': '11. Networking.pptx slides 32–34.'},
        '*Networking: What high-level role does HTTP play?': {
            'options': ['Application protocol for web traffic', 'Transport protocol for ordered bytes', 'Protocol for automatic IP assignment', 'Link-layer hardware address', 'IP address translation'], 'answer': 'Application protocol for web traffic',
            'explanation': 'The course identifies HTTP as a web application service on TCP port 80 (slide 36); the transcript limits it to high-level recognition.',
            'source': '11. Networking.pptx slide 36; transcripts/dec3_final.txt, HTTP recognition discussion (priority star).'},
    },
    "Parity and error correction": {
        '*Parity and error correction: Does 11010101 pass an even-parity check?': {
            'options': ['Yes, it has four 1 bits', 'Yes, it has five 1 bits', 'No, it has four 1 bits', 'No, it has five 1 bits', 'No, it has six 1 bits'], 'answer': 'No, it has five 1 bits',
            'explanation': '11010101 contains five 1 bits, an odd count (slide 8).',
            'source': '11. Networking.pptx slide 8; transcripts/dec3_final.txt, eight-bit even-parity example (priority star).'},
        '*Parity and error correction: What parity bit makes 0110100X have even parity?': {
            'options': ['0', '1', 'Either bit', 'Two bits are needed', 'No bit works'], 'answer': '1',
            'explanation': 'The seven data bits contain three 1s, so X = 1 makes the count four (slide 8).',
            'source': '11. Networking.pptx slide 8; transcripts/dec3_final.txt, missing parity-bit discussion (priority star).'},
        '*Parity and error correction: What parity bit makes 1011010X have odd parity?': {
            'options': ['0', '1', 'Either bit', 'Two bits are needed', 'No bit works'], 'answer': '1',
            'explanation': 'The seven data bits contain four 1s, so X = 1 makes the count odd (slide 8).',
            'source': '11. Networking.pptx slide 8; transcripts/dec3_final.txt, seven-bit odd-parity example (priority star).'},
        '*Parity and error correction: Which statement about one-dimensional even parity is true?': {
            'options': ['It detects any odd number of flipped bits', 'It corrects any single flipped bit', 'It detects every two-bit error', 'It locates each flipped bit', 'It adds one bit per data bit'], 'answer': 'It detects any odd number of flipped bits',
            'explanation': 'An odd number of flips changes the parity; an even number preserves it. A single parity bit cannot locate the error (slide 8).',
            'source': '11. Networking.pptx slide 8; transcripts/dec3_final.txt, qualitative comparison discussion (priority star).'},
        '*Parity and error correction: With even parity on every row and column, one data bit flips. What identifies its position?': {
            'options': ['The failing row only', 'The failing column only', 'The failing row and column intersection', 'The packet length', 'The first data bit'], 'answer': 'The failing row and column intersection',
            'explanation': 'The row and column checks locate a single flipped data bit at their intersection (slide 9).',
            'source': '11. Networking.pptx slide 9; transcripts/dec3_final.txt, two-dimensional parity comparison (priority star).'},
        '*Parity and error correction: Which statement about checksums and CRCs is true?': {
            'options': ['They detect corruption using extra check data', 'They reconstruct every damaged packet', 'They make parity bits unnecessary in every protocol', 'They identify every flipped bit position', 'They require no transmitted overhead'], 'answer': 'They detect corruption using extra check data',
            'explanation': 'Slide 10 describes checksums and CRCs as added checks for data corruption; their check data adds overhead.',
            'source': '11. Networking.pptx slide 10; transcripts/dec3_final.txt, qualitative checksums/CRC discussion (priority star).'},
    },
}
