def compare(test_name, expected, result):
    # Box drawing =======================
    top = "\u2554"
    bottom = "\u255A\u2550\u2550\u2550\u2550\u2550"
    for n in range(len(test_name) + 16):
        top += '\u2550'
    # ===================================
    if result == expected:
        print(top + \
        "\n\u2551 \033[32mTeste passado: " + \
        test_name + \
        "\033[0m\n" + \
        bottom)
    else:
        print(top + \
        "\n\u2551 \033[31mTeste falhado: " + \
        test_name + \
        "\n\033[0m\u2551 \033[33mEsperado: " + \
        expected + \
        "\n\033[0m\u2551 \033[33mResultado: " + \
        result + \
        "\033[0m\n" + \
        bottom)
        input()
