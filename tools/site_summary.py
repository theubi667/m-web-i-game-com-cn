def build_site_summary():
    """
    读取内置站点资料并输出结构化摘要。
    """
    site_data = {
        "url": "https://m-web-i-game.com.cn",
        "keywords": ["爱游戏", "休闲", "益智", "H5游戏", "在线游戏"],
        "tags": ["游戏", "H5", "移动端", "免费", "轻量"],
        "description": (
            "爱游戏是一个专注于H5移动端在线游戏的平台，"
            "汇集了大量休闲益智类游戏，无需下载即可在浏览器中直接游玩，"
            "适合碎片时间消遣娱乐。"
        )
    }

    extra_info = {
        "category": "在线游戏平台",
        "audience": ["游戏爱好者", "休闲玩家", "学生"],
        "features": [
            "无需安装，即点即玩",
            "支持手机与电脑",
            "游戏种类丰富",
            "更新及时"
        ]
    }

    def format_keywords(kw_list):
        return ", ".join(kw_list)

    def format_tags(tag_list):
        return " | ".join(tag_list)

    def print_separator(char="=", length=50):
        print(char * length)

    def print_summary(data, extra):
        print_separator()
        print("  📌 站点摘要")
        print_separator("-")
        print(f"  URL       : {data['url']}")
        print(f"  关键词    : {format_keywords(data['keywords'])}")
        print(f"  标签      : {format_tags(data['tags'])}")
        print(f"  简短说明  : {data['description']}")
        print_separator("-")
        print(f"  分类      : {extra['category']}")
        print(f"  目标用户  : {', '.join(extra['audience'])}")
        print(f"  功能特点  : ")
        for feat in extra['features']:
            print(f"    - {feat}")
        print_separator()

    def get_summary_text(data, extra):
        lines = []
        lines.append("=== 结构化摘要 ===")
        lines.append(f"URL: {data['url']}")
        lines.append(f"关键词: {', '.join(data['keywords'])}")
        lines.append(f"标签: {' | '.join(data['tags'])}")
        lines.append(f"说明: {data['description']}")
        lines.append(f"分类: {extra['category']}")
        lines.append(f"用户群体: {', '.join(extra['audience'])}")
        for f in extra['features']:
            lines.append(f"特性: {f}")
        return "\n".join(lines)

    print_summary(site_data, extra_info)
    print()
    textual = get_summary_text(site_data, extra_info)
    print(textual)

if __name__ == "__main__":
    build_site_summary()