import re

#  OPCODES 
OPCODES = {
    "ADD":"00000","ADDU":"00000","ADDH":"00000",
    "SUB":"00001","SUBU":"00001","SUBH":"00001",
    "MUL":"00010","MULU":"00010","MULH":"00010",
    "DIV":"00011","DIVU":"00011","DIVH":"00011",
    "MOD":"00100","MODU":"00100","MODH":"00100",
    "CMP":"00101",
    "AND":"00110","ANDU":"00110","ANDH":"00110",
    "OR":"00111","ORU":"00111","ORH":"00111",
    "NOT":"01000",
    "MOV":"01001","MOVU":"01001","MOVH":"01001",
    "LSL":"01010","LSR":"01011","ASR":"01100",
    "NOP":"01101","LD":"01110","ST":"01111",
    "BEQ":"10000","BGT":"10001","B":"10010","CALL":"10011",
    "RET":"10100","XOR":"10101"
}

CHECK = {
    "ADD":4,"ADDU":4,"ADDH":4,"SUB":4,"SUBU":4,"SUBH":4,
    "MUL":4,"MULU":4,"MULH":4,"DIV":4,"DIVU":4,"DIVH":4,
    "MOD":4,"MODU":4,"MODH":4,
    "CMP":3,
    "AND":4,"ANDU":4,"ANDH":4,
    "OR":4,"ORU":4,"ORH":4,
    "NOT":3,
    "MOV":3,"MOVU":3,"MOVH":3,
    "LSL":4,"LSR":4,"ASR":4,
    "NOP":1,
    "LD":4,"ST":4,
    "BEQ":2,"BGT":2,"B":2,"CALL":2,
    "RET":1,
    "XOR":4
}

#  Clean
def clean_line(line):
    line = line.split("//")[0]
    line = re.sub(r"[;,]", " ", line)
    return line.strip()

def tokenize(line):
    return [t.strip() for t in line.split() if t.strip()]

#Convert
def reg_bin(r):
    if not r.startswith("R"):
        return None
    try:
        return format(int(r[1:]) & 0xF, "04b")
    except:
        return None

def imm16(x):
    try:
        return format(int(x) & 0xFFFF, "016b")
    except:
        return None

def imm27(x):
    try:
        return format(int(x) & 0x7FFFFFF, "027b")
    except:
        return None

def bin_to_hex(b):
    if b is None or len(b) != 32:
        return "INVALID STATEMENT"
    return format(int(b, 2), "08X")

def get_modifier(op):
    if op.endswith("U"): return "01"
    if op.endswith("H"): return "10"
    return "00"

# Encoders
def alu_inst(v):
    opcode = OPCODES[v[0]]
    rd = reg_bin(v[1])
    rs1 = reg_bin(v[2])
    if rd is None or rs1 is None:
        return None

    
    if str(v[3]).startswith("R"):
        rs2 = reg_bin(v[3])
        if rs2 is None:
            return None
        return opcode + "0" + rd + rs1 + rs2 + "0"*14

    
    imm = imm16(v[3])
    if imm is None:
        return None

    mod = get_modifier(v[0])
    return opcode + "1" + rd + rs1 + mod + imm


def cmp_inst(v):
    opcode = OPCODES[v[0]]
    rs1 = reg_bin(v[1])
    if rs1 is None:
        return None

    if str(v[2]).startswith("R"):
        rs2 = reg_bin(v[2])
        return opcode + "0" + "0000" + rs1 + rs2 + "0"*14

    imm = imm16(v[2])
    mod = get_modifier(v[0])
    return opcode + "1" + "0000" + rs1 + mod + imm


def mov_not_inst(v):
    opcode = OPCODES[v[0]]
    rd = reg_bin(v[1])
    if rd is None:
        return None

    if str(v[2]).startswith("R"):
        rs = reg_bin(v[2])
        return opcode + "0" + rd + "0000" + rs + "0"*14

    imm = imm16(v[2])
    mod = get_modifier(v[0])
    return opcode + "1" + rd + "0000" + mod + imm


def ld_st_inst(v):
    opcode = OPCODES[v[0]]
    rd = reg_bin(v[1])
    rs1 = reg_bin(v[2])
    imm = imm16(v[3])

    if rd is None or rs1 is None or imm is None:
        return None

    return opcode + "1" + rd + rs1 + "00" + imm


def branch_inst(v, labelMap, pc):
    opcode = OPCODES[v[0]]
    target = v[1]

    if target in labelMap:
        offset = (labelMap[target] - pc - 4) // 4
    elif target.lstrip('-').isdigit():
        offset = int(target)
    else:
        return None

    imm = imm27(offset)
    return opcode + imm


def simple_inst(v):
    return OPCODES[v[0]] + "0"*27


#  ASSEMBLER 
def assemble(file):

    with open(file) as f:
        lines = f.readlines()

    instructions = []
    labelMap = {}
    pc = 0

    # PASS 1
    for line in lines:
        line = clean_line(line)
        if not line:
            continue

        if ":" in line:
            label, rest = line.split(":")
            labelMap[label.strip()] = pc
            line = rest.strip()
            if not line:
                continue

        instructions.append(tokenize(line))
        pc += 4

    # PASS 2
    pc = 0
    bin_out = []
    hex_out = []

    for v in instructions:
        op = v[0]
        base = op[:-1] if op.endswith(("U","H")) else op

        if op not in OPCODES or CHECK.get(op, 0) != len(v):
            binary = None

        elif base in ["ADD","SUB","MUL","DIV","MOD","AND","OR","LSL","LSR","ASR","XOR"]:
            binary = alu_inst(v)

        elif base == "CMP":
            binary = cmp_inst(v)

        elif base in ["MOV","NOT"]:
            binary = mov_not_inst(v)

        elif base in ["LD","ST"]:
            binary = ld_st_inst(v)

        elif base in ["CALL","B","BGT","BEQ"]:
            binary = branch_inst(v, labelMap, pc)

        elif base in ["NOP","RET"]:
            binary = simple_inst(v)

        else:
            binary = None

        if binary is None or len(binary) != 32:
            bin_out.append("INVALID STATEMENT")
            hex_out.append("INVALID STATEMENT")
        else:
            bin_out.append(binary)
            hex_out.append(bin_to_hex(binary))

        pc += 4

    open("output.bin","w").write("\n".join(bin_out))
    open("output.hex","w").write("\n".join(hex_out))

    print(" Done")


if __name__ == "__main__":
    assemble("input.asm")