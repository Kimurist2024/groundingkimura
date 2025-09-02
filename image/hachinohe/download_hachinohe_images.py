import os
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

# 保存したHTMLファイル
html_path = "/Users/kimura2003/Downloads/Research/image/hachinohe/平成23年(2011年)東北地方太平洋沖地震正射画像データ（オルソ画像）八戸地区（5月26日～9月9日撮影）.html"

# 出力先フォルダ
output_dir = "images"
os.makedirs(output_dir, exist_ok=True)

# 正しいベースURL（これが重要）
base_url = "https://saigai.gsi.go.jp/h23taiheiyo-zort/block/data/hachinohe/"

# ID抽出（HF713 など）
with open(html_path, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

ids = [td.get_text(strip=True) for td in soup.find_all("td") if td.get_text(strip=True).startswith(("HF", "IF"))]
ids = list(set(ids))  # 重複除去
ids.sort()

print(f"📦 検出されたID数: {len(ids)}")

# ダウンロード
for id_ in tqdm(ids, desc="📥 Downloading images"):
    filename = f"20110907-10-{id_}-a2.jpg"
    url = base_url + filename
    try:
        r = requests.get(url, timeout=15)
        if r.status_code == 200:
            with open(os.path.join(output_dir, filename), "wb") as f:
                f.write(r.content)
            print(f"✅ Downloaded: {filename}")
        else:
            print(f"❌ Not found: {filename}")
    except Exception as e:
        print(f"⚠️ Error downloading {filename}: {e}")
