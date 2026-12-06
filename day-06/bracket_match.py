"""Day 6: 用栈判断括号是否匹配。

用栈检查字符串中的圆括号、方括号、花括号是否正确配对：
- 遇到左括号就入栈；
- 遇到右括号时，栈顶必须是与之配对的左括号，否则不匹配；
- 结束时栈必须为空。

运行方法：
    python3 day-06/bracket_match.py
"""


def is_balanced(text):
    """判断 text 中的括号是否全部正确配对。"""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


if __name__ == "__main__":
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("([])") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("a + (b * [c - {d}])") is True
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("([)]") is False
    assert is_balanced("((())") is False
    assert is_balanced("{[}]") is False
    print("All tests passed.")
