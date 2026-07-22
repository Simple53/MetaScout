import os
import json
import urllib.request
import urllib.error
import datetime
import time

# Define output path
OUTPUT_DIR = r"G:\onedrive\smallprjs\test"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "game_analysis_report.md")

# Selected hot/popular games to analyze
GAMES = [
    {"appid": 730, "name": "Counter-Strike 2"},
    {"appid": 570, "name": "Dota 2"},
    {"appid": 578080, "name": "PUBG: BATTLEGROUNDS"},
    {"appid": 1172470, "name": "Apex Legends"},
    {"appid": 2358720, "name": "Black Myth: Wukong"},
    {"appid": 1245620, "name": "Elden Ring"},
    {"appid": 105600, "name": "Terraria"},
    {"appid": 271590, "name": "Grand Theft Auto V"},
    {"appid": 550, "name": "Left 4 Dead 2"},
    {"appid": 553850, "name": "Helldivers 2"}
]

def fetch_json(url, retries=3, delay=2):
    for i in range(retries):
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            with urllib.request.urlopen(req, timeout=15) as response:
                return json.loads(response.read().decode('utf-8'))
        except Exception as e:
            if i < retries - 1:
                print(f"Error fetching {url}: {e}. Retrying in {delay}s...")
                time.sleep(delay)
            else:
                print(f"Failed to fetch {url} after {retries} attempts: {e}")
                return None

def get_player_count(appid):
    url = f"https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid={appid}"
    data = fetch_json(url)
    if data and "response" in data and "player_count" in data["response"]:
        return data["response"]["player_count"]
    return 0


def get_game_reviews(appid):
    url = f"https://store.steampowered.com/appreviews/{appid}?json=1&language=all&purchase_type=all"
    data = fetch_json(url)
    if data and "query_summary" in data:
        summary = data["query_summary"]
        total_reviews = summary.get("total_reviews", 0)
        total_positive = summary.get("total_positive", 0)
        total_negative = summary.get("total_negative", 0)
        review_score_desc = summary.get("review_score_desc", "N/A")
        
        positive_ratio = (total_positive / total_reviews * 100) if total_reviews > 0 else 0
        return {
            "total_reviews": total_reviews,
            "positive_ratio": f"{positive_ratio:.1f}%",
            "review_score_desc": review_score_desc
        }
    return {"total_reviews": 0, "positive_ratio": "N/A", "review_score_desc": "N/A"}

def generate_report():
    print("Starting data collection...")
    report_data = []
    
    for game in GAMES:
        appid = game["appid"]
        name = game["name"]
        print(f"Fetching data for {name} ({appid})...")
        
        players = get_player_count(appid)
        time.sleep(1)
        reviews = get_game_reviews(appid)
        time.sleep(1)
        
        report_data.append({
            "name": name,
            "appid": appid,
            "players": players,
            "reviews": reviews
        })
        
    # Sort games by current player count descending
    report_data.sort(key=lambda x: x["players"], reverse=True)
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    markdown_content = f"""# Steam 热门游戏数据分析报告

**生成时间**: {now}
**报告范围**: 选取当前主流热门的 Steam 游戏，分析其在线玩家数与评价数据。

---

## 📊 核心数据一览 (按在线人数降序)

| 游戏名称 | AppID | 当前在线玩家数 👥 | 好评率 👍 | 评价状态 🏷️ | 总评价数 📝 |
| :--- | :--- | :--- | :--- | :--- | :--- |
"""
    
    for item in report_data:
        name = item["name"]
        appid = item["appid"]
        players = f"{item['players']:,}"
        pos_ratio = item["reviews"]["positive_ratio"]
        desc = item["reviews"]["review_score_desc"]
        total_revs = f"{item['reviews']['total_reviews']:,}"
        
        markdown_content += f"| **{name}** | [{appid}](https://store.steampowered.com/app/{appid}) | {players} | {pos_ratio} | {desc} | {total_revs} |\n"
        
    markdown_content += """
---

## 💡 数据洞察与简析

1. **玩家在线情况**:
   - 在线玩家数量在很大程度上反映了游戏的当前生命力与社区活跃度。竞技类长青游戏（如 *Counter-Strike 2*、*Dota 2*、*PUBG*）通常能维持极高且稳定的在线基数。
   - 单机大作（如 *Black Myth: Wukong*、*Elden Ring*）在发售初期会有爆发式增长，后期则主要依赖版本更新和 DLC 维持在线。

2. **评价与口碑关联**:
   - 好评率和在线人数并非完全正相关。部分好评率适中的游戏（如部分处于争议时期的服务型游戏）依然拥有庞大的在线群体，而高好评率的独立游戏在线人数可能由于受众面较窄而偏低。

*报告数据均通过 Steam Web API 及 Store API 实时获取。*
"""
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(markdown_content)
        
    print(f"Report successfully generated at: {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_report()
