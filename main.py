import os


def count_fields(line):
    pieces = line.split(b'"')
    state = 0
    total = 0
    n = len(pieces)
    i = 0
    while i < n:
        if state == 0:
            total += pieces[i].count(b',')
        if i == n - 1:
            break
        if state == 1 and i + 1 < n - 1 and pieces[i + 1] == b'':
            i += 2
            continue
        state = 1 - state
        i += 1
    return total + 1


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    name = None
    for f in os.listdir(in_dir):
        if f.endswith('.in'):
            name = f
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    case_id = name[:-3] if name.endswith('.in') else name
    with open(os.path.join(in_dir, name), 'rb') as fh:
        data = fh.read()
    if data == b'':
        lines = []
    else:
        parts = data.split(b'\n')
        if data.endswith(b'\n'):
            parts = parts[:-1]
        lines = parts
    out = bytearray()
    for line in lines:
        out += str(count_fields(line)).encode('ascii')
        out += b'\n'
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + '.out'), 'wb') as fh:
        fh.write(bytes(out))


if __name__ == '__main__':
    main()
