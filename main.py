import os

ENTRY = (
    "★★☆☆☆: I unjammed the office printer once in February, "
'then spent the rest of 2026 taking 83 calls '
    'as its emergency contact.'
)


def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, 'entry.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(ENTRY + '\n')
    print(ENTRY)


if __name__ == '__main__':
    main()
