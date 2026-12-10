"""Kiểm tra thẻ định dạng trong mô tả sản phẩm người bán đăng lên Tiki."""


def find_tags(text):
    """Có sẵn. List các bộ (vị trí, thẻ) theo thứ tự xuất hiện; thẻ là chuỗi dạng <ten>, </ten> hoặc <ten/> với ten chỉ gồm chữ cái."""
    tags = []
    i = 0
    while i < len(text):
        if text[i] == "<":
            end = text.find(">", i)
            if end != -1:
                inner = text[i + 1:end]
                core = inner[1:] if inner.startswith("/") else inner
                core = core[:-1] if core.endswith("/") and not inner.startswith("/") else core
                if core.isalpha():
                    tags.append((i, text[i:end + 1]))
                    i = end + 1
                    continue
        i += 1
    return tags


def check_tags(text):
    """None nếu mọi thẻ mở, đóng đúng cặp và đúng thứ tự lồng; ngược lại là dòng mô tả lỗi đầu tiên."""
    tags = find_tags(text)
    open_tags = []
    
    for position, tag in tags:
        if tag.startswith("</"):
            closing_name = tag[2:-1].lower()
            if len(open_tags) == 0:
                return f"Thẻ {tag} ở vị trí {position} không có thẻ mở"

            opening_name, opening_tag, opening_position = open_tags[-1]
            if closing_name != opening_name:
                return f"Thẻ {tag} ở vị trí {position} không khớp với {opening_tag} ở vị trí {opening_position}"

            open_tags.pop()
        elif tag.endswith("/>"):
            continue
        else:
            opening_name = tag[1:-1].lower()
            opening_tag = f"<{opening_name}>"
            open_tags.append((opening_name, opening_tag, position))

    if len(open_tags) > 0:
        opening_name, opening_tag, opening_position = open_tags[-1]
        return f"Thẻ {opening_tag} ở vị trí {opening_position} chưa đóng"

    return None


def review_message(text):
    """Dòng kết quả duyệt mô tả."""
    error_message = check_tags(text)
    if error_message is not None:
        return f"Từ chối: {error_message}"

    tag_count = len(find_tags(text))
    return f"Hợp lệ ({tag_count} thẻ)."


if __name__ == "__main__":
    samples = [
        "<b>Tai nghe</b> <i>chống ồn</i><br/>Pin <b>30 giờ</b>",
        "<b>Giảm <i>50%</b></i>",
        "Giá < 100k, </u>bảo hành 12 tháng",
        "<B>Hàng chính hãng</b>",
        "<ul><li>Màu đen<li>Màu trắng</ul>",
        "Không có thẻ nào",
    ]
    for text in samples:
        print(review_message(text))
