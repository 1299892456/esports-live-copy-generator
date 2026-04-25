# 导入库
import requests
import json

# 从 config 导入配置
from config import API_KEY, BASE_URL, MODEL_EP

# 请求头
headers = {
    "Authorization": API_KEY,
    "Content-Type": "application/json"
}

# ==============
# 核心函数：生成电竞直播文案
# ==============
def generate_live_copy(game_name, streamer_style, live_topic, highlight_event, platform="抖音"):
    
    # 不同平台风格
    platform_style = {
        "抖音": "短视频风格，开头抓眼球，带话题标签，适合15-30秒口播，活泼有网感",
        "B站": "内容详细，有梗，适合长视频和专栏",
        "快手": "接地气，口语化，节奏快，互动感强"
    }

    # 构造提示词
    prompt = f"""
    你是专业电竞直播文案师，帮我生成{platform}平台文案。
    游戏：{game_name}
    主播风格：{streamer_style}
    直播主题：{live_topic}
    直播亮点：{highlight_event}

    要求：
    1. {platform_style[platform]}
    2. 输出三部分：【直播预告文案】、【直播切片文案】、【口播稿】
    3. 语言自然、有网感
    4. 最后加合适的话题标签
    """

    data = {
        "model": MODEL_EP,
        "messages": [{"role": "user", "content": prompt}]
    }

    # 发送请求
    response = requests.post(BASE_URL, json=data, headers=headers)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return "文案生成失败，请检查API配置"

# ==============
# 主程序入口
# ==============
def main():
    print("=" * 40)
    print("电竞直播文案生成器 v1.0")
    print("=" * 40)

    game = input("请输入游戏名称：")
    style = input("请输入主播风格：")
    topic = input("请输入直播主题：")
    highlight = input("请输入直播亮点：")
    platform = input("平台（抖音/B站/快手）：") or "抖音"

    print("\nAI 正在生成文案...\n")
    content = generate_live_copy(game, style, topic, highlight, platform)
    
    print("=" * 50)
    print(content)
    print("=" * 50)

if __name__ == "__main__":
    main()