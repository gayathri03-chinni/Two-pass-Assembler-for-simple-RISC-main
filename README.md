# Two-Pass Assembler for Simple RISC

A Python-based **Two-Pass Assembler for a Simple RISC Processor**, designed to translate assembly language programs into machine-readable hexadecimal instructions. The project implements symbol-table generation, instruction encoding, label resolution, and machine-code generation through a two-pass assembly process.

## Project Overview

An assembler is a system software tool that converts assembly language instructions into machine code that a processor can execute.

This project implements a two-pass assembler for a custom Simple RISC instruction set architecture (ISA). It analyzes assembly source code, identifies labels and symbols, resolves memory addresses, and generates the corresponding hexadecimal machine code.

The project also includes a web-based interface that allows users to enter assembly programs and execute the assembler through a Node.js backend.

## Key Features

- **Two-Pass Assembly:** Separates symbol identification and machine-code generation into two stages.
- **Symbol Table Generation:** Identifies labels and stores their corresponding instruction addresses.
- **Label Resolution:** Resolves symbolic references, including branch and jump targets.
- **Instruction Encoding:** Converts supported assembly instructions into their binary and hexadecimal representations.
- **Machine Code Generation:** Produces hexadecimal output from assembly source code.
- **Web-Based Interface:** Provides a simple interface for entering assembly programs and viewing generated output.
- **Backend Integration:** Uses Node.js to connect the web interface with the assembler executable.

## Architecture and Working Methodology

The assembler follows a two-pass approach:

### Pass 1 – Symbol Table Generation

The first pass scans the assembly source code and:

1. Reads the assembly instructions sequentially.
2. Identifies labels and symbolic declarations.
3. Maintains the location counter to track instruction addresses.
4. Stores each label and its corresponding address in the symbol table.
5. Prepares the information required for resolving symbolic references.

### Pass 2 – Machine Code Generation

The second pass processes the assembly program again and:

1. Reads each instruction.
2. Identifies the instruction type and its operands.
3. Resolves labels using the symbol table generated during Pass 1.
4. Encodes opcode, register fields, immediate values, and address fields according to the supported ISA format.
5. Generates the corresponding machine-code representation.
6. Converts the encoded instructions into hexadecimal output.

### Overall Workflow

```text
       Assembly Source Code
                |
                v
       +------------------+
       |     PASS 1       |
       |                  |
       | Label Detection |
       | Address Tracking|
       | Symbol Table     |
       +------------------+
                |
                v
       +------------------+
       |     PASS 2       |
       |                  |
       | Instruction      |
       | Decoding         |
       | Label Resolution |
       | Machine Encoding |
       +------------------+
                |
                v
       Machine Code Generation
                |
                v
          Hexadecimal Output
```

## Technology Stack

| Component | Technology |
|---|---|
| Assembler Implementation | Python |
| Frontend | HTML, CSS, JavaScript |
| Backend | Node.js |
| Machine Code Output | Binary / Hexadecimal |
| Version Control | Git and GitHub |

## Project Structure

```text
Two-pass-Assembler-for-simple-RISC-main/
│
├── assembler.py        # Python assembler implementation
├── assembler.exe       # Executable assembler
├── server.js           # Node.js backend
├── index.html          # Web-based user interface
├── input.asm           # Sample assembly input
├── output.hex          # Generated machine-code output (if present)
├── package.json        # Node.js project configuration
├── package-lock.json   # Dependency lock file
├── .gitignore          # Git ignored files
└── README.md           # Project documentation
```

*The exact files may vary depending on the project version.*

## Getting Started

### Prerequisites

- Python 3.x
- Node.js and npm
- A modern web browser
- Git (optional, for cloning the repository)

### 1. Clone the Repository

```bash
git clone https://github.com/gayathri03-chinni/Two-pass-Assembler-for-simple-RISC-main.git
```

### 2. Navigate to the Project Directory

```bash
cd Two-pass-Assembler-for-simple-RISC-main
```

### 3. Install Node.js Dependencies

```bash
npm install
```

### 4. Run the Application

```bash
node server.js
```

Open the local URL displayed by the server in your browser.

### 5. Assemble a Program

1. Enter or load a Simple RISC assembly program in the web interface.
2. Submit the assembly source code.
3. The backend invokes the assembler.
4. The assembler performs symbol-table generation and machine-code encoding.
5. View the generated hexadecimal output.

## Example Input

The following is an illustrative assembly-program structure. Use instructions and syntax supported by the implemented Simple RISC ISA.

```asm
; Example assembly structure
; Replace with valid instructions
; supported by the assembler.
```

## Learning Outcomes

Through this project, the following concepts were explored and implemented:

- Assembler design and system software fundamentals.
- Two-pass assembly algorithms.
- Symbol-table construction and address management.
- Instruction formats and machine-code encoding.
- Label and address resolution.
- Integration of Python-based tools with a Node.js backend.
- Development of a browser-based interface for a system software application.

## Future Improvements

- Expand support for additional instruction formats and addressing modes.
- Improve assembler error reporting and syntax validation.
- Add detailed symbol-table visualization.
- Provide binary and hexadecimal output in downloadable formats.
- Add automated test cases for instruction encoding and label resolution.

## Author

**Nimmagadda Sai Gayathri**

B.Tech – Electronics and Communication Engineering  
Indian Institute of Technology Patna

- GitHub: [@gayathri03-chinni](https://github.com/gayathri03-chinni)

---

*Developed as a system software project to understand assembler design, instruction encoding, and the translation of assembly language into machine code.*
